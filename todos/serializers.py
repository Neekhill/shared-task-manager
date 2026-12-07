
from rest_framework import serializers
from .models import TaskList,Task


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = "__all__"
        extra_kwargs = {
            "task_list": {
                "required": False
            }
        }
        
class TaskListSerializer(serializers.ModelSerializer):

    tasks = TaskSerializer(many=True, read_only=True)
    
    class Meta:
        model = TaskList
        fields = "__all__"

