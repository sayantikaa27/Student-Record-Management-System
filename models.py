
from django.db import models

class Student(models.Model):

    student_name = models.CharField(max_length=100)
    register_number = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    programme = models.CharField(max_length=100)

    def __str__(self):
        return self.student_name
