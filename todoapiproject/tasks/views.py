from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from .models import Task 
from .serializers import TaskSerializer
from rest_framework.viewsets import ModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def index(request):
    tasks = Task.objects.filter(owner=request.user).order_by('-created_at')

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        Task.objects.create(
            owner=request.user,
            title=title,
            description=description
        )
        return redirect('index')

    return render(request, 'index.html', {'tasks': tasks})


def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description')
        task.completed = 'completed' in request.POST
        task.save()
        return redirect('index')

    return render(request, 'update.html', {'task': task})


def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('index')

    return render(request, 'delete.html', {'task': task})

class Page(PageNumberPagination):
    page_size=3
    page_size_query_param = 'page_size'
    
    
class TaskViewSet(ModelViewSet):
    queryset=Task.objects.all()
    serializer_class=TaskSerializer
    pagination_class=Page
    permission_classes=[IsAuthenticated]
    filter_backends=[DjangoFilterBackend]
    filterset_fields=['id']

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

