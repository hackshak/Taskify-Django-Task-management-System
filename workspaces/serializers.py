from django.contrib.auth.models import User
from rest_framework import serializers

from accounts.serializers import UserMiniSerializer
from .models import Workspace, WorkspaceMember


class WorkspaceSerializer(serializers.ModelSerializer):
    owner = UserMiniSerializer(read_only=True)
    members_count = serializers.SerializerMethodField()

    class Meta:
        model = Workspace
        fields = [
            "id",
            "name",
            "description",
            "owner",
            "members_count",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["owner", "created_at", "updated_at"]

    def get_members_count(self, obj):
        return obj.members.count()


class WorkspaceMemberSerializer(serializers.ModelSerializer):
    user = UserMiniSerializer(read_only=True)

    class Meta:
        model = WorkspaceMember
        fields = [
            "id",
            "workspace",
            "user",
            "role",
            "joined_at",
        ]
        read_only_fields = ["workspace", "user", "joined_at"]


class AddWorkspaceMemberSerializer(serializers.Serializer):
    user_id = serializers.IntegerField()
    role = serializers.ChoiceField(
        choices=[
            WorkspaceMember.Role.ADMIN,
            WorkspaceMember.Role.MANAGER,
            WorkspaceMember.Role.MEMBER,
        ]
    )

    def validate_user_id(self, value):
        try:
            user = User.objects.get(id=value)
        except User.DoesNotExist:
            raise serializers.ValidationError("User does not exist.")

        workspace = self.context["workspace"]

        if WorkspaceMember.objects.filter(workspace=workspace, user=user).exists():
            raise serializers.ValidationError("User is already a member of this workspace.")

        return value

    def create(self, validated_data):
        workspace = self.context["workspace"]
        user = User.objects.get(id=validated_data["user_id"])

        return WorkspaceMember.objects.create(
            workspace=workspace,
            user=user,
            role=validated_data["role"],
        )