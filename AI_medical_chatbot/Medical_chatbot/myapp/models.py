from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class Login(AbstractUser):
    userType = models.CharField(max_length=100)
    viewPass = models.CharField(max_length=100, null=True)
    
class UserReg(models.Model):
    name = models.CharField(max_length=100, null=True)
    email = models.EmailField(max_length=100, null=True)
    phone = models.IntegerField(null=True, blank=True)
    address = models.CharField(max_length=300, null=True)
    image = models.ImageField(null=True, upload_to="profile")
    loginid = models.ForeignKey(Login, on_delete=models.CASCADE, null=True)    
    
class DoctorReg(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    image = models.ImageField(null=True, upload_to="profile")
    loginid = models.ForeignKey(Login, on_delete=models.CASCADE, null=True) 
    pharmacy_license_number = models.CharField(max_length=255)
    specialization=models.CharField(max_length=255,default="")

    def __str__(self):
        return self.name
    
class PharmacistReg(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    address = models.TextField()
    image = models.ImageField(null=True, upload_to="profile")
    loginid = models.ForeignKey(Login, on_delete=models.CASCADE, null=True) 
    pharmacy_license_number = models.CharField(max_length=255)
    pharmacy_name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
    
class Appointments(models.Model):
    date=models.DateField()
    time=models.TimeField()
    desc=models.CharField(max_length=255,null=True, blank=True)
    status=models.CharField(max_length=255,null=True, blank=True)
    did=models.ForeignKey(DoctorReg, on_delete=models.CASCADE, null=True)
    uid=models.ForeignKey(UserReg, on_delete=models.CASCADE, null=True)
    
class Products(models.Model):
    name=models.CharField(max_length=255)
    price=models.IntegerField()
    desc=models.CharField(max_length=255,null=True, blank=True)
    qty=models.IntegerField()
    image = models.ImageField(null=True, upload_to="profile")
    pid=models.ForeignKey(PharmacistReg, on_delete=models.CASCADE, null=True)
    
class Order(models.Model):
    Pharmacist=models.ForeignKey(PharmacistReg,on_delete=models.CASCADE,null=True)
    pid=models.ForeignKey(Products,on_delete=models.CASCADE,null=True)
    uid=models.ForeignKey(UserReg,on_delete=models.CASCADE,null=True)
    price=models.IntegerField()
    date=models.DateField(auto_now_add=True)
    status=models.CharField(max_length=50,default='Ordered')