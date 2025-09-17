from django.db import models

# Create your models here.
class studentform(models.Model):
    name=models.CharField(max_length=30)
    age=models.PositiveSmallIntegerField()
    email=models.CharField(max_length=50)
    phone=models.CharField(max_length=10)
    address=models.CharField(max_length=100)
    gender=models.CharField(max_length=10)


    def __str__(self):
        return self.name
