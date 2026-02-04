from django.db import models
from django.contrib.auth.models  import AbstractUser

class CustomUserModel(AbstractUser):
    USER_ROLE=[
        ('Admin','Admin'),
        ('User','User'),
    ]
    user_type=models.CharField(choices=USER_ROLE, max_length=100,null=True)
    def __str__(self):
        return self.username
    
class Department(models.Model):
    name=models.CharField(max_length=100,null=True)
    location=models.CharField(max_length=100,null=True)
    def __str__(self):
        return self.name


class Doctor(models.Model):
    Doctor_specialization=[
        ('Neurosurgeons','Neurosurgeons'),
        ('Cardiothoracic','Cardiothoracic'),
        ('Orthopedic','Orthopedic'),
    ]
    name=models.CharField(max_length=100,null=True)
    specialization=models.CharField(choices=Doctor_specialization,max_length=100,null=True)
    phone=models.CharField(max_length=100,null=True)
    email=models.EmailField(null=True)
    department=models.ForeignKey(Department,on_delete=models.CASCADE,null=True)
    def __str__(self):
        return self.name

class Patient(models.Model):
    Gender_choice=[
        ('Male','Male'),
        ('Female','Female'),
        ('Other','Other'),
    ]
    pat_user=models.OneToOneField(CustomUserModel, on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=100,null=True)
    age=models.IntegerField(null=True)
    gender=models.CharField(choices=Gender_choice,max_length=100,null=True)
    phone=models.IntegerField(null=True)
    address=models.TextField(null=True)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,null=True)
    def __str__(self):
        return self.name

class Appointment(models.Model):
    status_select=[
        ('Pending','Pending'),
        ('Completed','Completed'),
        ('Cancelled','Cancelled'),
    ]
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,null=True)
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,null=True)
    appointment_date=models.DateTimeField(auto_now_add=True,null=True)
    status=models.CharField(choices=status_select,max_length=100,null=True)
    def __str__(self):
        return f'{self.patient}-{self.status}'

