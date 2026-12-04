# from django.urls import path, include
# from .views import (
#     DoctorAPIView,
#     PatientAPIView,
#     SlotAPIView,
#     AvailableSlotsAPIView,
#     DoctorSlotsAPIView,
#     AppointmentAPIView,
#     BookAppointmentAPIView,
#     GenerateSlotsAPIView,
#     DoctorViewSet,
#     PatientViewSet,
#     AppointmentViewSet,
#     SlotViewSet
# )
# from rest_framework.routers import DefaultRouter

# router = DefaultRouter()

# router.register('doctors', DoctorViewSet, basename='doctor')
# router.register('patients', PatientViewSet, basename='patient')
# router.register('appointments', AppointmentViewSet, basename='appointment')
# router.register('slots', SlotViewSet, basename='slot')


# urlpatterns = [
#     path("", include(router.urls)),
#     # Doctors
#     path("doctors/", DoctorAPIView.as_view()),
#     path("doctors/<int:pk>/", DoctorAPIView.as_view()),
#     path("doctors/create/", DoctorAPIView.as_view()),
#     path("doctors/update/<int:pk>/", DoctorAPIView.as_view()),
#     path("doctors/delete/<int:pk>/", DoctorAPIView.as_view()),
#     # Patients
#     path("patients/", PatientAPIView.as_view()),
#     path("patients/<int:pk>", PatientAPIView.as_view()),
#     path("patients/create/", PatientAPIView.as_view()),
#     path("patients/update/<int:pk>/", PatientAPIView.as_view()),
#     path("patients/delete/<int:pk>/", PatientAPIView.as_view()),
#     # Slots
#     path("slots/", SlotAPIView.as_view()),
#     path("slots/available/", AvailableSlotsAPIView.as_view()),
#     path("doctors/slots/<int:pk>/", DoctorSlotsAPIView.as_view()),
#     path("slots/generate/", GenerateSlotsAPIView.as_view()),
#     # Appointments
#     path("appointments/", AppointmentAPIView.as_view()),
#     path("appointments/book/", BookAppointmentAPIView.as_view()),
# ]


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

