from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.exceptions import PermissionDenied
from rest_framework.filters import SearchFilter, OrderingFilter

from activity_logs.services import create_activity_log
from workspaces.models import Workspace
from workspaces.utils import (
    is_workspace_member,
    is_manager_or_above,
    is_admin_or_owner,
)
from .models import Project
from .serializers import ProjectReadSerializer, ProjectWriteSerializer


class ProjectListCreateAPIView(generics.ListCreateAPIView):
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["name", "description"]
    ordering_fields = ["created_at", "start_date", "end_date", "status"]
    ordering = ["-created_at"]

    def get_workspace(self):
        workspace = get_object_or_404(Workspace, id=self.kwargs["workspace_id"])

        if not is_workspace_member(self.request.user, workspace):
            raise PermissionDenied("You are not a member of this workspace.")

        return workspace

    def get_queryset(self):
        workspace = self.get_workspace()

        return (
            Project.objects.filter(workspace=workspace)
            .select_related("workspace", "created_by")
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return ProjectWriteSerializer
        return ProjectReadSerializer

    def perform_create(self, serializer):
        workspace = self.get_workspace()

        if not is_manager_or_above(self.request.user, workspace):
            raise PermissionDenied("Only owner, admin, or manager can create projects.")

        project = serializer.save(
            workspace=workspace,
            created_by=self.request.user,
        )

        create_activity_log(
            user=self.request.user,
            workspace=workspace,
            project=project,
            action=f"{self.request.user.username} created project '{project.name}'",
        )


class ProjectDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    def get_queryset(self):
        return (
            Project.objects.filter(workspace__members__user=self.request.user)
            .select_related("workspace", "created_by")
            .distinct()
        )

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return ProjectWriteSerializer
        return ProjectReadSerializer

    def perform_update(self, serializer):
        project = self.get_object()
        workspace = project.workspace

        if not is_manager_or_above(self.request.user, workspace):
            raise PermissionDenied("Only owner, admin, or manager can update projects.")

        old_status = project.status
        updated_project = serializer.save()

        if old_status != updated_project.status:
            create_activity_log(
                user=self.request.user,
                workspace=workspace,
                project=updated_project,
                action=(
                    f"{self.request.user.username} changed project "
                    f"'{updated_project.name}' status from {old_status} "
                    f"to {updated_project.status}"
                ),
            )

    def perform_destroy(self, instance):
        workspace = instance.workspace

        if not is_admin_or_owner(self.request.user, workspace):
            raise PermissionDenied("Only owner or admin can delete projects.")

        instance.delete()