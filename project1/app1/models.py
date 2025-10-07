from django.db import models
from django.contrib.auth.models import AbstractUser
from random import randint
# Create your models here.

class User(AbstractUser):
    phone=models.BigIntegerField(max_length=15)
    is_verified=models.BooleanField(default=False)
    otp=models.CharField(max_length=10)
    
    def generate_otp(self):
        send_otp=str(randint(1000,9999))+str(self.id)
        self.otp=send_otp
        self.save()