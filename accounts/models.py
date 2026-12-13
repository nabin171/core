from django.db import models

# Create your models here.
class Students(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    address=models.CharField(null=True,blank=True)

class Car(models.Model):
    name=models.CharField(max_length=100)
    speed=models.IntegerField(default=50)