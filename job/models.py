from django.db import models 
from django.contrib.auth.models import User  

class Employer(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    company=models.CharField(max_length=200)
    website=models.URLField(blank=True)  

    def __str__(self):
        return self.company


class Job(models.Model):
    employer=models.ForeignKey(Employer,on_delete=models.CASCADE)
    title=models.CharField(max_length=50)
    description=models.TextField(max_length=150)
    salary=models.IntegerField(null=True,blank=True)
    is_active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title    
    
class Application(models.Model):
    candidate=models.ForeignKey(User,on_delete=models.CASCADE)
    job=models.ForeignKey(Job,on_delete=models.CASCADE,related_name='applications')
    #resume=models.CharField(max_length=250)
    resume = models.FileField(upload_to='resumes/')
    applied_at=models.DateTimeField(auto_now_add=True)
    





    

# Create your models here.
