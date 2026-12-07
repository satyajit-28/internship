
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    DoctorViewSet,
    PatientViewSet,
    AppointmentViewSet,
    SlotViewSet,
    AvailableSlotsAPIView,
    DoctorSlotsAPIView,
    BookAppointmentAPIView,
    GenerateSlotsAPIView,
)

router = DefaultRouter()

# ViewSet routes
router.register("doctors", DoctorViewSet, basename="doctor")
router.register("patients", PatientViewSet, basename="patient")
router.register("appointments", AppointmentViewSet, basename="appointment")
router.register("slots", SlotViewSet, basename="slot")


urlpatterns = [
    # Automatically generated ViewSet URLs
    path("", include(router.urls)),

    # Custom API endpoints
    path("slots/available/", AvailableSlotsAPIView.as_view()),
    path("doctors/slots/<int:pk>/", DoctorSlotsAPIView.as_view()),
    path("slots/generate/", GenerateSlotsAPIView.as_view()),
    path("appointments/book/", BookAppointmentAPIView.as_view()),
]

