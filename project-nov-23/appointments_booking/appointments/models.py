from django.db import models
from django.contrib.auth import user

from doctors.models import Doctor
from slots.models import Slot


class Appointment(models.Model):
    appointment_id = models.BigAutoField(primary_key=True)
    patient = models.ForeignKey(
        user,
        on_delete=models.CASCADE

    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE
    )
    slot = models.ForeignKey(
        Slot,
        on_delete=models.CASCADE
    )
    status = models.CharField(max_length=20, default='Booked')
    booked_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.patient} - {self.doctor}"