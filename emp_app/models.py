from django.db import models
from datetime import date
# Create your models here.

class Dep(models.Model):
    name = models.CharField(max_length=50, null= False)
    location = models.CharField(max_length=100)
    
    
    def __str__(self):
        return self.name
    
    

class Role(models.Model):
    name = models.CharField(max_length=100, null= False)
    
    def __str__(self):
        return self.name

class Employee(models.Model):
    first_name = models.CharField(max_length=50, null= False)
    last_name = models.CharField(max_length=50, null= False)
    salary = models.IntegerField()
    bonus = models.IntegerField()
    phone = models.CharField(max_length=10, null= False)
    dept = models.ForeignKey(Dep, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    hire_date = models.DateField(default= date.today)
    
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
