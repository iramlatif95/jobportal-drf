from rest_framework import serializers 
from.models import Job,Employer,Application 
from django.contrib.auth.models import User   

class EmployerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Employer  
        fields='__all__'  

class JobSerializer(serializers.ModelSerializer):
    class Meta:
        model=Job 
        fields='__all__'

class ApplicationSerializer(serializers.ModelSerializer):
    candidate = serializers.StringRelatedField(read_only=True)  
    class Meta:
        model=Application
        fields='__all__'

