from http.client import CREATED

from django.db.models.signals import pre_save, post_save, pre_delete, post_delete
from django.dispatch import receiver
from .models import Doctor, Patient, Appointment, Slot


# 1. Before appointment is saveed
@receiver(pre_save, sender=Appointment)
def appointment_before_save(sender, instance, **kwargs):
    print("Appointment is about tobe saved")


# 2. After appointment is saved
@receiver(post_save, sender=Appointment)
def appointment_after_save(sender, instance, **kwargs):
    created = kwargs.get("created", False)
    if created:
        print("New appointment created")

        print(f"Patient: {instance.patient}")

        print(f"Doctor: {instance.doctor}")
    else:
        print("Appointment updated")


# 3. Before Doctor is deleted
@receiver(pre_delete, sender=Doctor)
def doctor_before_delete(sender, instance, **kwargs):
    print(f"Doctor deleting: {instance}")


# 4. After doctor is deleted
@receiver(post_delete, sender=Doctor)
def doctor_after_delete(sender, instance, **kwargs):
    print(f"Doctor deleted: {instance}")


