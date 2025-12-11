from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    register = models.IntegerField(unique=True)
    tamil = models.IntegerField()
    english = models.IntegerField()
    tamil_grade = models.CharField(max_length=5)
    english_grade = models.CharField(max_length=5)
    total = models.IntegerField()

