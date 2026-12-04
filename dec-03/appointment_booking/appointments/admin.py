from django.contrib import admin
from .models import Patient, Doctor, Slot, Appointment

admin.site.register(Patient)
admin.site.register(Doctor)
admin.site.register(Slot)
admin.site.register(Appointment)
