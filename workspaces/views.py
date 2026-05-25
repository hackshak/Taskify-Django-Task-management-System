from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from activity_logs.services import create_activity_log
from .models import Workspace, WorkspaceMember
from .serializers import (
    WorkspaceSerializer,
    WorkspaceMemberSerializer,
    AddWorkspaceMemberSerializer,
)
from .utils import is_admin_or_owner, is_owner


class WorkspaceViewSet(viewsets.ModelViewSet):
    serializer_class = WorkspaceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Workspace.objects.filter(members__user=self.request.user)
            .select_related("owner")
            .prefetch_related("members__user")
            .distinct()
        )

    def perform_create(self, serializer):
        workspace = serializer.save(owner=self.request.user)

        WorkspaceMember.objects.create(
            workspace=workspace,
            user=self.request.user,
            role=WorkspaceMember.Role.OWNER,
        )

        create_activity_log(
            user=self.request.user,
            workspace=workspace,
            action=f"{self.request.user.username} created workspace '{workspace.name}'",
        )

    def perform_update(self, serializer):
        workspace = self.get_object()

        if not is_admin_or_owner(self.request.user, workspace):
            raise PermissionDenied("Only owner or admin can update workspace.")

        serializer.save()

    def perform_destroy(self, instance):
        if not is_owner(self.request.user, instance):
            raise PermissionDenied("Only workspace owner can delete workspace.")

        instance.delete()

    @action(detail=True, methods=["get", "post"], url_path="members")
    def members(self, request, pk=None):
        workspace = self.get_object()

        if request.method == "GET":
            members = workspace.members.select_related("user")
            serializer = WorkspaceMemberSerializer(members, many=True)
            return Response(serializer.data)

        if not is_admin_or_owner(request.user, workspace):
            raise PermissionDenied("Only owner or admin can add members.")

        serializer = AddWorkspaceMemberSerializer(
            data=request.data,
            context={"workspace": workspace},
        )
        serializer.is_valid(raise_exception=True)
        member = serializer.save()

        create_activity_log(
            user=request.user,
            workspace=workspace,
            action=f"{request.user.username} added {member.user.username} as {member.role}",
        )

        response_serializer = WorkspaceMemberSerializer(member)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)