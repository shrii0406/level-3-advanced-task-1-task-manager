from rest_framework import generics
from rest_framework.permissions import AllowAny
from django.contrib.auth.models import User
from .serializers import UserRegistrationSerializer


# Create your views here.

class UserRegistrationView(generics.CreateAPIView):
    """
    An endpoint for new users to register.
    """
    queryset = User.objects.all()
    # AllowAny means anyone can access this endpoint, even without being logged in.
    permission_classes = (AllowAny,)
    serializer_class = UserRegistrationSerializer
