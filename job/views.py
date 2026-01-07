from django.shortcuts import render

from rest_framework import viewsets,filters,permissions
from django_filters.rest_framework import DjangoFilterBackend
from .models import Job, Application, Employer
from .serializers import JobSerializer, ApplicationSerializer, EmployerSerializer 
#from rest_framework import permissions
from .permissions import IsEmployerOrReadOnly






class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticated, IsEmployerOrReadOnly]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['title','salary']
    search_fields = ['title', 'description']

    def get_queryset(self):
        if self.request.user.is_staff: 
            return Job.objects.all()
        return Job.objects.filter(is_active=True)

    
    def perform_create(self, serializer):
        serializer.save(employer=self.request.user.employer)  
class ApplicationViewSet(viewsets.ModelViewSet):
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(candidate=self.request.user)

    def perform_create(self, serializer):
        serializer.save(candidate=self.request.user)

class EmployerViewSet(viewsets.ModelViewSet):
    serializer_class = EmployerSerializer
    queryset = Employer.objects.all()
    permission_classes = [permissions.IsAuthenticated]



# Create your views here.
