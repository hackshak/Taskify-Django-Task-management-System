from rest_framework import serializers

from accounts.serializers import UserMiniSerializer
from .models import Comment


class CommentReadSerializer(serializers.ModelSerializer):
    user = UserMiniSerializer(read_only=True)
    task_title = serializers.CharField(source="task.title", read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "task",
            "task_title",
            "user",
            "message",
            "created_at",
            "updated_at",
        ]


class CommentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ["message"]

    def validate_message(self, value):
        if not value.strip():
            raise serializers.ValidationError("Comment message cannot be empty.")

        return value