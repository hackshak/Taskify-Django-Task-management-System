from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.exceptions import PermissionDenied

from projects.models import Project
from tasks.models import Task
from workspaces.models import Workspace
from workspaces.utils import is_workspace_member
from .models import ActivityLog
from .serializers import ActivityLogSerializer


class WorkspaceActivityLogListAPIView(generics.ListAPIView):
    serializer_class = ActivityLogSerializer

    def get_queryset(self):
        workspace = get_object_or_404(
            Workspace,
            id=self.kwargs["workspace_id"],
        )

        if not is_workspace_member(self.request.user, workspace):
            raise PermissionDenied("You are not a member of this workspace.")

        return (
            ActivityLog.objects.filter(workspace=workspace)
            .select_related("workspace", "project", "task", "user")
        )


class ProjectActivityLogListAPIView(generics.ListAPIView):
    serializer_class = ActivityLogSerializer

    def get_queryset(self):
        project = get_object_or_404(
            Project.objects.select_related("workspace"),
            id=self.kwargs["project_id"],
        )

        if not is_workspace_member(self.request.user, project.workspace):
            raise PermissionDenied("You are not a member of this workspace.")

        return (
            ActivityLog.objects.filter(project=project)
            .select_related("workspace", "project", "task", "user")
        )


class TaskActivityLogListAPIView(generics.ListAPIView):
    serializer_class = ActivityLogSerializer

    def get_queryset(self):
        task = get_object_or_404(
            Task.objects.select_related("project", "project__workspace"),
            id=self.kwargs["task_id"],
        )

        if not is_workspace_member(self.request.user, task.project.workspace):
            raise PermissionDenied("You are not a member of this workspace.")

        return (
            ActivityLog.objects.filter(task=task)
            .select_related("workspace", "project", "task", "user")
        )