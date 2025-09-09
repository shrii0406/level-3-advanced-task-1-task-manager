from django.db import models
from django.contrib.auth.models import User  # To link tasks to a user

# Create your models here.


class Task(models.Model):
    # The user who created the task. One user can have many tasks.
    # on_delete=models.CASCADE means if a user is deleted, their tasks will also be deleted.
    owner = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='tasks')

    # The title of the task. Max length of 200 characters.
    title = models.CharField(max_length=200)

    # A detailed description of the task. Can be left blank.
    description = models.TextField(blank=True, null=True)

    # A boolean to check if the task is completed or not. Default is False.
    completed = models.BooleanField(default=False)

    # Timestamp for when the task was created. Automatically set when created.
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        # This is how the task will be represented in the admin panel or shell.
        return self.title

    class Meta:
        # Order tasks by when they were created, with the newest first.
        ordering = ['-created_at']
