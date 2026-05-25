from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "name",
        "workspace",
        "status",
        "created_by",
        "start_date",
        "end_date",
        "created_at",
    ]
    search_fields = ["name", "workspace__name", "created_by__username"]
    list_filter = ["status", "created_at"]