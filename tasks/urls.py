from django.urls import path

from .views import TaskListCreateAPIView, TaskDetailAPIView, MyTasksAPIView

urlpatterns = [
    path(
        "projects/<int:project_id>/tasks/",
        TaskListCreateAPIView.as_view(),
        name="project-tasks",
    ),
    path(
        "tasks/my/",
        MyTasksAPIView.as_view(),
        name="my-tasks",
    ),
    path(
        "tasks/<int:pk>/",
        TaskDetailAPIView.as_view(),
        name="task-detail",
    ),
]