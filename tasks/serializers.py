from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        # fields = '__all__' # To include all fields
        # We will explicitly list fields for better control
        fields = ['id', 'title', 'description',
                  'completed', 'created_at', 'owner']
        # We make the 'owner' field read-only because it should be set automatically
        read_only_fields = ['owner']
