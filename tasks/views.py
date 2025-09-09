from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwner

# Create your views here.


class TaskViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing task instances.
    """
    serializer_class = TaskSerializer
    # The user must be logged in to see any tasks
    permission_classes = [IsAuthenticated, IsOwner]

    def get_queryset(self):
        """
        This view should return a list of all the tasks
        for the currently authenticated user.
        """
        return self.request.user.tasks.all()

    def perform_create(self, serializer):
        """
        Set the owner of the task to the currently logged-in user.
        """
        serializer.save(owner=self.request.user)
