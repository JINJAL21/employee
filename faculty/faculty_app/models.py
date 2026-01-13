from django.db import models

# Create your models here.

class WorkLogModel(models.Model):

    batch = models.CharField(max_length=30)

    title = models.CharField(max_length=50)

    remarks = models.CharField(max_length=30)

    tommorows_topic = models.CharField(max_length=50)

    verified = models.CharField(max_length=20)

    owner = models.CharField(max_length=20)