from django.urls import path

from .views import CommentListCreateAPIView, CommentDetailAPIView

urlpatterns = [
    path(
        "tasks/<int:task_id>/comments/",
        CommentListCreateAPIView.as_view(),
        name="task-comments",
    ),
    path(
        "comments/<int:pk>/",
        CommentDetailAPIView.as_view(),
        name="comment-detail",
    ),
]