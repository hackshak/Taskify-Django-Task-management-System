from django.urls import path

from .views import (
    WorkspaceActivityLogListAPIView,
    ProjectActivityLogListAPIView,
    TaskActivityLogListAPIView,
)

urlpatterns = [
    path(
        "workspaces/<int:workspace_id>/activity-logs/",
        WorkspaceActivityLogListAPIView.as_view(),
        name="workspace-activity-logs",
    ),
    path(
        "projects/<int:project_id>/activity-logs/",
        ProjectActivityLogListAPIView.as_view(),
        name="project-activity-logs",
    ),
    path(
        "tasks/<int:task_id>/activity-logs/",
        TaskActivityLogListAPIView.as_view(),
        name="task-activity-logs",
    ),
]