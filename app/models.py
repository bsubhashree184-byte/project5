from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100,null=False,blank=False)
    email=models.EmailField(unique=True)
    designation=models.CharField()
    salary=models.IntegerField()

def __str__(self):
    return self.name
    
