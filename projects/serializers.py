from rest_framework import serializers

from accounts.serializers import UserMiniSerializer
from .models import Project


class ProjectReadSerializer(serializers.ModelSerializer):
    created_by = UserMiniSerializer(read_only=True)
    workspace_name = serializers.CharField(source="workspace.name", read_only=True)

    class Meta:
        model = Project
        fields = [
            "id",
            "workspace",
            "workspace_name",
            "name",
            "description",
            "status",
            "start_date",
            "end_date",
            "created_by",
            "created_at",
            "updated_at",
        ]


class ProjectWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = [
            "name",
            "description",
            "status",
            "start_date",
            "end_date",
        ]

    def validate(self, attrs):
        start_date = attrs.get("start_date")
        end_date = attrs.get("end_date")

        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError(
                "Project end date cannot be before start date."
            )

        return attrs