from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Student(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE,null=True, blank=True)
    name = models.CharField(max_length=30)
    course = models.CharField(max_length=30)
    image= models.ImageField(upload_to='photos/', null=True, blank=True)

    def __str__(self):
        return self.name