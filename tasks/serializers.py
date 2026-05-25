from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework import serializers

from accounts.serializers import UserMiniSerializer
from workspaces.utils import is_workspace_member
from .models import Task


class TaskReadSerializer(serializers.ModelSerializer):
    assigned_to = UserMiniSerializer(read_only=True)
    created_by = UserMiniSerializer(read_only=True)
    project_name = serializers.CharField(source="project.name", read_only=True)
    workspace_id = serializers.IntegerField(source="project.workspace.id", read_only=True)
    workspace_name = serializers.CharField(source="project.workspace.name", read_only=True)

    class Meta:
        model = Task
        fields = [
            "id",
            "project",
            "project_name",
            "workspace_id",
            "workspace_name",
            "title",
            "description",
            "assigned_to",
            "created_by",
            "status",
            "priority",
            "due_date",
            "created_at",
            "updated_at",
        ]


class TaskCreateUpdateSerializer(serializers.ModelSerializer):
    assigned_to = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        allow_null=True,
        required=False,
    )

    class Meta:
        model = Task
        fields = [
            "title",
            "description",
            "assigned_to",
            "status",
            "priority",
            "due_date",
        ]

    def validate_due_date(self, value):
        if value and value < timezone.localdate():
            raise serializers.ValidationError("Due date cannot be in the past.")
        return value

    def validate(self, attrs):
        project = self.context.get("project")

        if not project and self.instance:
            project = self.instance.project

        assigned_to = attrs.get("assigned_to")

        if assigned_to and not is_workspace_member(
            assigned_to,
            project.workspace,
        ):
            raise serializers.ValidationError(
                "Assigned user must be a member of the workspace."
            )

        return attrs