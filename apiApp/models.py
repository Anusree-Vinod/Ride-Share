from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

#user model
class User(AbstractUser):
    name = models.CharField(max_length=50,null=True,blank=True)
    email = models.CharField(max_length=50,null=True,blank=True,unique=True)
    password = models.CharField(max_length=50,null=True,blank=True)
    username = None

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []


class Ride(models.Model):
    rider = models.CharField(max_length=50,null=True,blank=True)
    driver = models.CharField(max_length=50,null=True,blank=True)
    pickup_location = models.CharField(max_length=50,null=True,blank=True)
    dropoff_location = models.CharField(max_length=50,null=True,blank=True)
    status = models.CharField(max_length=50,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)