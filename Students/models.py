from django.db import models

# Create your models here.
class Member(models.Model):
    firstname=models.CharField(max_length=255)
    lastname=models.CharField(max_length=255)
    unrollno=models.IntegerField(unique=True)
    email=models.EmailField(unique=True)

class MyTable(models.Model):

    name=models.CharField(max_length=255)
    subject=models.CharField(max_length=255)
    email=models.EmailField(max_length=255, unique=True)
