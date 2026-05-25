from django.urls import path

from .views import ProjectListCreateAPIView, ProjectDetailAPIView

urlpatterns = [
    path(
        "workspaces/<int:workspace_id>/projects/",
        ProjectListCreateAPIView.as_view(),
        name="workspace-projects",
    ),
    path(
        "projects/<int:pk>/",
        ProjectDetailAPIView.as_view(),
        name="project-detail",
    ),
]