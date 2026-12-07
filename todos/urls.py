
from django.urls import path
from .views import TaskListAPIView, TaskListDetailAPIView, TaskAPIView

urlpatterns = [
    path("lists/", TaskListAPIView.as_view(), name="task-list"),
    path("lists/<int:id>/", TaskListDetailAPIView.as_view(), name="task-list-detail"),
    path("lists/<int:id>/tasks/", TaskAPIView.as_view(), name="task-create"),
    path("lists/<int:id>/tasks/<int:task_id>/", TaskAPIView.as_view(), name="task-detail"),
]