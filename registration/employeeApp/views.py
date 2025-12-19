from django.shortcuts import render
from rest_framework import generics
from .models import employeeModel
from .serializers import employeeSerializer
from django.shortcuts import render
# Create your views here.

class employeeListCreate(generics.ListCreateAPIView):
    queryset = employeeModel.objects.all()
    serializer_class = employeeSerializer


class employeeUpdateDelete(generics.RetrieveUpdateDestroyAPIView):
    queryset = employeeModel.objects.all()
    serializer_class = employeeSerializer
    lookup_field = 'pk'

