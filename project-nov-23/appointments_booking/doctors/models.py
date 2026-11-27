from django.db import models

# Create your models here.

class Doctor(models.Model):
    doctor_id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100, blank=False)
    specialization = models.CharField(max_length=100, blank=False)
    qualification = models.CharField(max_length=100)
    consultation_fee = models.PositiveIntegerField(default=0)
    experience = models.PositiveIntegerField(default=0)
    email = models.EmailField(unique=True, blank=False)
    phone = models.CharField(max_length=15, unique=True)

    def __str__(self):
        return self.name
    

