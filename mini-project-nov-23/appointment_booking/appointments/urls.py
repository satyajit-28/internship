from django.urls import path
from .views import (
    DoctorAPIView,
    PatientAPIView,
    SlotAPIView,
    AvailableSlotsAPIView,
    DoctorSlotsAPIView,
    AppointmentAPIView,
    BookAppointmentAPIView,
    GenerateSlotsAPIView,
)

urlpatterns = [
    # Doctors
    path("doctors/", DoctorAPIView.as_view()),
    path("doctors/<int:pk>/", DoctorAPIView.as_view()),
    path("doctors/create/", DoctorAPIView.as_view()),
    path("doctors/update/<int:pk>/", DoctorAPIView.as_view()),
    path("doctors/delete/<int:pk>/", DoctorAPIView.as_view()),
    # Patients
    path("patients/", PatientAPIView.as_view()),
    path("patients/<int:pk>", PatientAPIView.as_view()),
    path("patients/create/", PatientAPIView.as_view()),
    path("patients/update/<int:pk>/", PatientAPIView.as_view()),
    path("patients/delete/<int:pk>/", PatientAPIView.as_view()),
    # Slots
    path("slots/", SlotAPIView.as_view()),
    path("slots/available/", AvailableSlotsAPIView.as_view()),
    path("doctors/slots/<int:pk>/", DoctorSlotsAPIView.as_view()),
    path("slots/generate/", GenerateSlotsAPIView.as_view()),
    # Appointments
    path("appointments/", AppointmentAPIView.as_view()),
    path("appointments/book/", BookAppointmentAPIView.as_view()),
]
