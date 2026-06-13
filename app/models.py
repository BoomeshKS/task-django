from django.db import models

# Create your models here.
class Patient(models.Model):
    name = models.CharField(max_length=200)
    age = models.IntegerField()
    gender = models.CharField(max_length=200)
    number = models.IntegerField()
    issues = models.CharField(max_length=200)

    def __str__(self):
        return self.name