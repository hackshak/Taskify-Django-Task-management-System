from rest_framework import serializers

from accounts.serializers import UserMiniSerializer
from .models import ActivityLog


class ActivityLogSerializer(serializers.ModelSerializer):
    user = UserMiniSerializer(read_only=True)
    workspace_name = serializers.CharField(source="workspace.name", read_only=True)
    project_name = serializers.CharField(source="project.name", read_only=True)
    task_title = serializers.CharField(source="task.title", read_only=True)

    class Meta:
        model = ActivityLog
        fields = [
            "id",
            "workspace",
            "workspace_name",
            "project",
            "project_name",
            "task",
            "task_title",
            "user",
            "action",
            "created_at",
        ]