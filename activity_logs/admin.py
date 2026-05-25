from django.contrib import admin

from .models import ActivityLog


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "workspace",
        "project",
        "task",
        "user",
        "action",
        "created_at",
    ]
    search_fields = [
        "action",
        "workspace__name",
        "project__name",
        "task__title",
        "user__username",
    ]
    list_filter = ["created_at"]