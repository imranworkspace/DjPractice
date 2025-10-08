from django.db import models

# Create your models here.
class StudentModel(models.Model):
    roll=models.IntegerField()
    std_name=models.CharField(max_length=25)
    std_email=models.EmailField()

    def __str__(self):
        return self.std_name
