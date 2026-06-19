from django.db import models

class Register(models.Model):  
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    password = models.CharField(max_length=200)