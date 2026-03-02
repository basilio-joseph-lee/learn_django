from django.shortcuts import render
from rest_framework import generics
from .models import TestTable
from .serializers import testTableSerializer

# Create your views here.

class getAllUsers(generics.ListAPIView):
    queryset = TestTable.objects.all()
    serializer_class = testTableSerializer

class insertUser(generics.CreateAPIView):
    queryset = TestTable.objects.all()
    serializer_class = testTableSerializer