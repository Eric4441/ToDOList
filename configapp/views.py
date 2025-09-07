from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from .models import Task
from django.contrib.auth.decorators import login_required

@login_required
def task_list(request):
    user = request.user
    if user.is_superuser:  # Teacher (admin)
        tasks = Task.objects.all()
    else:  # Student
        tasks = Task.objects.filter(user=user, done=False)

    data = [{"id": task.id, "title": task.title, "done": task.done} for task in tasks]
    return JsonResponse(data, safe=False)


@login_required
def task_detail(request, pk):
    user = request.user
    if user.is_superuser:  # Teacher (admin)
        task = get_object_or_404(Task, pk=pk)
    else:  # Student
        task = get_object_or_404(Task, pk=pk, user=user)

    data = {"id": task.id, "title": task.title, "done": task.done}
    return JsonResponse(data)


# # Hamma tasklarni olish va yangi task qo‘shish
# @api_view(['GET', 'POST'])
# def task_list(request):
#     if request.method == 'GET':
#         tasks = Task.objects.all().order_by('-created_at')
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
#
#     if request.method == 'POST':
#         serializer = TaskSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
# # Bitta task bilan ishlash (GET, PUT, DELETE)
# @api_view(['GET', 'PUT', 'DELETE'])
# def task_detail(request, pk):
#     try:
#         task = Task.objects.get(pk=pk)
#     except Task.DoesNotExist:
#         return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)
#
#     if request.method == 'GET':
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)
#
#     if request.method == 'PUT':
#         serializer = TaskSerializer(task, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     if request.method == 'DELETE':
#         task.delete()
#         return Response({"message": "Task deleted"}, status=status.HTTP_204_NO_CONTENT)


# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def task_list(request):
#     if request.method == 'GET':
#         # Agar admin bo'lsa → hamma narsani ko'rsin
#         if request.user.is_staff:
#             tasks = Task.objects.all().order_by('-created_at')
#         else:
#             # Oddiy foydalanuvchi → faqat o'zining va completed=False bo'lganlarini ko'rsin
#             tasks = Task.objects.filter(user=request.user, completed=False).order_by('-created_at')
#
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
#
#     if request.method == 'POST':
#         data = request.data.copy()
#         data['user'] = request.user.id  # foydalanuvchini avtomatik qo'shamiz
#         serializer = TaskSerializer(data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
# # Bitta task bilan ishlash
# @api_view(['GET', 'PUT', 'DELETE'])
# @permission_classes([IsAuthenticated])
# def task_detail(request, pk):
#     try:
#         task = Task.objects.get(pk=pk)
#     except Task.DoesNotExist:
#         return Response({"error": "Task not found"}, status=status.HTTP_404_NOT_FOUND)
#
#     # Oddiy user faqat o'z tasklarini ko'rishi mumkin
#     if not request.user.is_staff and task.user != request.user:
#         return Response({"error": "Permission denied"}, status=status.HTTP_403_FORBIDDEN)
#
#     if request.method == 'GET':
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)
#
#     if request.method == 'PUT':
#         data = request.data.copy()
#         data['user'] = task.user.id  # userni o'zgartirmaymiz
#         serializer = TaskSerializer(task, data=data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#     if request.method == 'DELETE':
#         task.delete()
#         return Response({"message": "Task deleted"}, status=status.HTTP_204_NO_CONTENT)
