from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.exceptions import PermissionDenied

from activity_logs.services import create_activity_log
from tasks.models import Task
from workspaces.utils import is_workspace_member, is_admin_or_owner
from .models import Comment
from .serializers import CommentReadSerializer, CommentWriteSerializer


class CommentListCreateAPIView(generics.ListCreateAPIView):
    def get_task(self):
        task = get_object_or_404(Task, id=self.kwargs["task_id"])
        workspace = task.project.workspace

        if not is_workspace_member(self.request.user, workspace):
            raise PermissionDenied("You are not a member of this workspace.")

        return task

    def get_queryset(self):
        task = self.get_task()

        return (
            Comment.objects.filter(task=task)
            .select_related("task", "task__project", "task__project__workspace", "user")
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return CommentWriteSerializer
        return CommentReadSerializer

    def perform_create(self, serializer):
        task = self.get_task()

        comment = serializer.save(
            task=task,
            user=self.request.user,
        )

        create_activity_log(
            user=self.request.user,
            workspace=task.project.workspace,
            project=task.project,
            task=task,
            action=f"{self.request.user.username} commented on task '{task.title}'",
        )


class CommentDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    def get_queryset(self):
        return (
            Comment.objects.filter(
                task__project__workspace__members__user=self.request.user
            )
            .select_related("task", "task__project", "task__project__workspace", "user")
            .distinct()
        )

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return CommentWriteSerializer
        return CommentReadSerializer

    def perform_update(self, serializer):
        comment = self.get_object()

        if comment.user_id != self.request.user.id:
            raise PermissionDenied("You can only update your own comment.")

        serializer.save()

    def perform_destroy(self, instance):
        workspace = instance.task.project.workspace

        user_owns_comment = instance.user_id == self.request.user.id
        user_is_admin_or_owner = is_admin_or_owner(self.request.user, workspace)

        if not user_owns_comment and not user_is_admin_or_owner:
            raise PermissionDenied("You cannot delete this comment.")

        instance.delete()