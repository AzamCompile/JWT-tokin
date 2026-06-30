
from .models import CustomUser
from rest_framework import generics

from accounts.serializers import CustomUserSerializers


# Create your views here.
class RegisterAPIView(generics.CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializers
