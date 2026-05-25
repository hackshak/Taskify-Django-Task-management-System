from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "project",
        "assigned_to",
        "created_by",
        "status",
        "priority",
        "due_date",
        "created_at",
    ]
    search_fields = [
        "title",
        "project__name",
        "assigned_to__username",
        "created_by__username",
    ]
    list_filter = ["status", "priority", "due_date", "created_at"]