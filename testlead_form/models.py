from django.db import models

from django.db import models
from authication.models import User  # import your custom user model

class StudentForm(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_form')
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    college = models.CharField(max_length=100)
    batch = models.CharField(max_length=20)
    degree = models.CharField(max_length=50)
    grade = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.name} - {self.user.email}"


