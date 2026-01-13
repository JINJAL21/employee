from django.db import models

# Create your models here.
#name,role,place,salary

class EmployeeModel(models.Model):

    name = models.CharField(max_length=30)

    role = models.CharField(max_length=40)

    place = models.CharField(max_length=50)

    salary = models.IntegerField()

#python manage.py makemigrations
#python manage.py migrate
