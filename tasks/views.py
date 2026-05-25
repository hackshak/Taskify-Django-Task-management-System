from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics
from rest_framework.exceptions import PermissionDenied
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.response import Response

from activity_logs.services import create_activity_log
from projects.models import Project
from workspaces.utils import (
    is_workspace_member,
    is_manager_or_above,
)
from .models import Task
from .serializers import TaskReadSerializer, TaskCreateUpdateSerializer


class TaskListCreateAPIView(generics.ListCreateAPIView):
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["status", "priority", "assigned_to", "due_date"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "due_date", "priority", "status"]
    ordering = ["-created_at"]

    def get_project(self):
        project = get_object_or_404(Project, id=self.kwargs["project_id"])
        workspace = project.workspace

        if not is_workspace_member(self.request.user, workspace):
            raise PermissionDenied("You are not a member of this workspace.")

        return project

    def get_queryset(self):
        project = self.get_project()

        return (
            Task.objects.filter(project=project)
            .select_related(
                "project",
                "project__workspace",
                "assigned_to",
                "created_by",
            )
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return TaskCreateUpdateSerializer
        return TaskReadSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["project"] = self.get_project()
        return context

    def perform_create(self, serializer):
        project = self.get_project()
        workspace = project.workspace

        if not is_manager_or_above(self.request.user, workspace):
            raise PermissionDenied("Only owner, admin, or manager can create tasks.")

        task = serializer.save(
            project=project,
            created_by=self.request.user,
        )

        create_activity_log(
            user=self.request.user,
            workspace=workspace,
            project=project,
            task=task,
            action=f"{self.request.user.username} created task '{task.title}'",
        )

        if task.assigned_to:
            create_activity_log(
                user=self.request.user,
                workspace=workspace,
                project=project,
                task=task,
                action=(
                    f"{self.request.user.username} assigned task "
                    f"'{task.title}' to {task.assigned_to.username}"
                ),
            )


class TaskDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    def get_queryset(self):
        return (
            Task.objects.filter(project__workspace__members__user=self.request.user)
            .select_related(
                "project",
                "project__workspace",
                "assigned_to",
                "created_by",
            )
            .distinct()
        )

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return TaskCreateUpdateSerializer
        return TaskReadSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()

        if self.get_object():
            context["project"] = self.get_object().project

        return context

    def update(self, request, *args, **kwargs):
        task = self.get_object()
        workspace = task.project.workspace

        user_is_manager_or_above = is_manager_or_above(request.user, workspace)
        user_is_assigned = task.assigned_to_id == request.user.id

        if not user_is_manager_or_above:
            if not user_is_assigned:
                raise PermissionDenied("You are not allowed to update this task.")

            allowed_fields = {"status"}
            incoming_fields = set(request.data.keys())

            if not incoming_fields.issubset(allowed_fields):
                raise PermissionDenied("Assigned member can only update task status.")

        old_status = task.status
        old_priority = task.priority
        old_due_date = task.due_date
        old_assigned_to = task.assigned_to

        partial = kwargs.pop("partial", False)
        serializer = self.get_serializer(
            task,
            data=request.data,
            partial=partial,
        )
        serializer.is_valid(raise_exception=True)
        updated_task = serializer.save()

        if old_status != updated_task.status:
            create_activity_log(
                user=request.user,
                workspace=workspace,
                project=updated_task.project,
                task=updated_task,
                action=(
                    f"{request.user.username} changed task "
                    f"'{updated_task.title}' status from {old_status} "
                    f"to {updated_task.status}"
                ),
            )

        if old_priority != updated_task.priority:
            create_activity_log(
                user=request.user,
                workspace=workspace,
                project=updated_task.project,
                task=updated_task,
                action=(
                    f"{request.user.username} changed task "
                    f"'{updated_task.title}' priority from {old_priority} "
                    f"to {updated_task.priority}"
                ),
            )

        if old_due_date != updated_task.due_date:
            create_activity_log(
                user=request.user,
                workspace=workspace,
                project=updated_task.project,
                task=updated_task,
                action=(
                    f"{request.user.username} changed task "
                    f"'{updated_task.title}' due date"
                ),
            )

        if old_assigned_to != updated_task.assigned_to:
            new_assignee = (
                updated_task.assigned_to.username
                if updated_task.assigned_to
                else "unassigned"
            )

            create_activity_log(
                user=request.user,
                workspace=workspace,
                project=updated_task.project,
                task=updated_task,
                action=(
                    f"{request.user.username} reassigned task "
                    f"'{updated_task.title}' to {new_assignee}"
                ),
            )

        read_serializer = TaskReadSerializer(updated_task)
        return Response(read_serializer.data)

    def perform_destroy(self, instance):
        workspace = instance.project.workspace

        if not is_manager_or_above(self.request.user, workspace):
            raise PermissionDenied("Only owner, admin, or manager can delete tasks.")

        instance.delete()


class MyTasksAPIView(generics.ListAPIView):
    serializer_class = TaskReadSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["status", "priority", "due_date"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "due_date", "priority", "status"]
    ordering = ["-created_at"]

    def get_queryset(self):
        return (
            Task.objects.filter(assigned_to=self.request.user)
            .select_related(
                "project",
                "project__workspace",
                "assigned_to",
                "created_by",
            )
        )