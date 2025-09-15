from django import path
from .views import TaskLisCreate, TaskDetail

urlpatterns = [
	path('tasks/', TaskListCreate.as_view(), name="task-list"),
	path('tasks/<int:pk>', TaskDetail.as_view(), name='task-detail')
]