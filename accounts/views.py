from django.shortcuts import render
from .models import User
from .serializers import RegisterSerializer
from rest_framework import generics

class RegisterView(generics.ListCreateAPIView):
    serializer_class = RegisterSerializer
    # queryset = User.objects.all()