from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import TaskList, Task
from .serializers import TaskListSerializer, TaskSerializer



class TaskListAPIView(APIView):

     def get(self, request):

        task_lists = TaskList.objects.all()
        serializer = TaskListSerializer(task_lists, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

     def post(seld, request):
        serializer = TaskListSerializer(data = request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                {
                    "message": "Successfully created the task list",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class TaskListDetailAPIView(APIView):

    def get(self, request, id):
        try:
            task_list = TaskList.objects.get(id = id)
            serializer = TaskListSerializer(task_list)

            return Response(
                    serializer.data,
                    status=status.HTTP_200_OK
                )
    
        except TaskList.DoesNotExist:
             return Response(
                {"error": "Task list not found"},
                status=status.HTTP_404_NOT_FOUND
            )

    
    def patch(self, request, id):
        try:
            task_list = TaskList.objects.get(id=id)
            serializer = TaskListSerializer(
                    task_list,
                    request.data,
                    partial=True
                )

            if serializer.is_valid():
                serializer.save()

                return Response(
                    serializer.data,
                    status=status.HTTP_200_OK
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        except TaskList.DoesNotExist:
             return Response(
                {"error": "Task list not found"},
                status=status.HTTP_404_NOT_FOUND
            )


    def delete(self, request, id):
        try:
            task_list = TaskList.objects.get(id=id)
            task_list.delete()

            return Response(
                {"message": "Task list deleted successfully"},
                status=status.HTTP_200_OK
            )

        except TaskList.DoesNotExist:
             return Response(
                {"error": "Task list not found"},
                status=status.HTTP_404_NOT_FOUND
            )


class TaskAPIView(APIView):

    def post(self, request, id):
        try:
            task_list = TaskList.objects.get(id = id)
            serializer = TaskSerializer(data = request.data)

            if serializer.is_valid():
                serializer.save(task_list=task_list)

                return Response(
                    {
                        "message": "Successfully created the task",
                        "data": serializer.data
                    },
                    status=status.HTTP_201_CREATED
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        except TaskList.DoesNotExist:
            return Response(
                {"error": "Task list not found"},
                status=status.HTTP_404_NOT_FOUND
            )
  
    def patch(self, request, id, task_id):
        try:
            task_list = TaskList.objects.get(id = id)
            task = Task.objects.get(
                    id = task_id, 
                    task_list = task_list
                )

            serializer = TaskSerializer(task, data = request.data, partial=True)

            if serializer.is_valid():
                serializer.save()

                return Response(
                    {
                        "message": "Successfully Updated the task",
                        "data": serializer.data
                    },
                    status=status.HTTP_200_OK
                )

            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        except TaskList.DoesNotExist:
            return Response(
                {"error": "Task list not found"},
                status=status.HTTP_404_NOT_FOUND
            )

    def delete(self, request, id, task_id):

        try:
            task_list = TaskList.objects.get(id=id)

            task = Task.objects.get(
                id=task_id,
                task_list=task_list
            )

            task.delete()

            return Response(
                {"message": "Task deleted successfully"},
                status=status.HTTP_200_OK
            )

        except TaskList.DoesNotExist:
            return Response(
                {"error": "Task list not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        except Task.DoesNotExist:
            return Response(
                {"error": "Task not found in this list"},
                status=status.HTTP_404_NOT_FOUND
            )


