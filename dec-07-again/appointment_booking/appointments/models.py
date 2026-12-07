from django.db import models
from django.conf import settings
from datetime import time


class Base(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    email = models.EmailField()
    address = models.TextField()

    class Meta:
        abstract = True


class Patient(Base):
    patient_id = models.BigAutoField(primary_key=True)

    # Link Patient profile with CustomUser
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="patient_profile",
        null=True,
        blank=True,
    )

    age = models.PositiveIntegerField()
    weight = models.PositiveIntegerField()
    blood_group = models.CharField(max_length=10)
    gender = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} | {self.created_at}"


class Doctor(Base):
    doctor_id = models.BigAutoField(primary_key=True)

    # Link Doctor profile with CustomUser
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="doctor_profile",
        null=True,
        blank=True,
    )

    specialization = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    consultation_fee = models.PositiveIntegerField(default=0)
    experience = models.PositiveIntegerField(default=0)
    in_time = models.TimeField(default=time(9, 0))
    out_time = models.TimeField(default=time(17, 0))

    def __str__(self):
        return f"{self.doctor_id} | {self.name} | {self.qualification}"


class Slot(models.Model):
    slot_id = models.BigAutoField(primary_key=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.doctor.name} | {self.date} | {self.start_time}"


class Appointment(models.Model):
    appointment_id = models.BigAutoField(primary_key=True)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    slot = models.ForeignKey(Slot, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, default="BOOKED")
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.name} | {self.slot.date}"
