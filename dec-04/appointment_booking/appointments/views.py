from django.shortcuts import render
from django.utils import timezone

from datetime import datetime, timedelta


from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


from .models import Doctor, Patient, Slot, Appointment
from .serializers import (
    DoctorSerializer,
    PatientSerializer,
    SlotSerializer,
    AppointmentSerializer,
    AvailableSlotSerializer,
)

from rest_framework.viewsets import ModelViewSet, ReadOnlyModelViewSet
from .pagination import DoctorPagination, PatientPagination, AppointmentPagination, SlotPagination
from django.core.cache import cache

class DoctorAPIView(APIView):

    def get(self, request, pk=None):

        if pk:
            doctor = Doctor.objects.get(pk=pk)
            serializer = DoctorSerializer(doctor, many=False)

            return Response(serializer.data)

        doctors = Doctor.objects.all()
        serializer = DoctorSerializer(doctors, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = DoctorSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def put(self, request, pk):
        doctor = Doctor.objects.get(pk=pk)

        serializer = DoctorSerializer(doctor, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):

        doctor = Doctor.objects.get(pk=pk)

        doctor.delete()

        return Response({"message": "Doctor deleted successfully!"})


class PatientAPIView(APIView):

    def get(self, request, pk=None):

        if pk:
            patient = Patient.objects.get(pk=pk)
            serializer = PatientSerializer(patient, many=False)

            return Response(serializer.data)

        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = PatientSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

    def put(self, request, pk):
        patient = Patient.objects.get(pk=pk)

        serializer = PatientSerializer(patient, data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):
        patient = Patient.objects.get(pk=pk)

        patient.delete()

        return Response({"message": "Patient deleted successfully!"})


class SlotAPIView(APIView):

    def get(self, request):
        slots = Slot.objects.all()
        serializer = SlotSerializer(slots, many=True)

        return Response(serializer.data)


class AppointmentAPIView(APIView):

    def get(self, request):
        appointments = Appointment.objects.all()
        serializer = AppointmentSerializer(appointments, many=True)

        return Response(serializer.data)


class DoctorSlotsAPIView(APIView):

    def get(self, request, pk):
        slots = Slot.objects.filter(doctor_id=pk, is_booked=False)

        serializer = SlotSerializer(slots, many=True)

        return Response(serializer.data)


class BookAppointmentAPIView(APIView):

    def post(self, request):
        patient_id = request.data.get("patient_id")
        slot_id = request.data.get("slot_id")

        if not patient_id or not slot_id:
            return Response(
                {"message": "patient_id and slot_id are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        patient = Patient.objects.filter(pk=patient_id).first()
        if not patient:
            return Response(
                {"message": "Patient not found"}, status=status.HTTP_404_NOT_FOUND
            )

        slot = Slot.objects.filter(pk=slot_id).first()
        if not slot:
            return Response(
                {"message": "Slot not found"}, status=status.HTTP_404_NOT_FOUND
            )

        if slot.is_booked:
            return Response(
                {"message": "Slot already booked"}, status=status.HTTP_409_CONFLICT
            )

        appointment = Appointment.objects.create(
            doctor=slot.doctor, patient=patient, slot=slot
        )

        slot.is_booked = True
        slot.save()

        serializer = AppointmentSerializer(appointment)

        return Response(serializer.data, status=status.HTTP_201_CREATED)


class AvailableSlotsAPIView(APIView):

    def get(self, request):
        doctor_id = request.query_params.get("doctor_id")
        date_str = request.query_params.get("date")

        # patient need to provide doctor_is or date
        # if he dont provide then error will trigger
        if not doctor_id and not date_str:
            return Response(
                {"message": "Provide doctor_id or date (or both)."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        slots = Slot.objects.filter(is_booked=False)

        if doctor_id:
            if not doctor_id.isdigit():
                return Response(
                    {"message": "doctor_id must be a number."},
                    status=status.HTTP_400_BAD_REQUEST,
                )
            if not Doctor.objects.filter(pk=doctor_id).exists():
                return Response(
                    {"message": "Doctor not found."},
                    status=status.HTTP_404_NOT_FOUND,
                )
            slots = slots.filter(doctor_id=doctor_id)

        if date_str:
            try:
                date = datetime.strptime(date_str, "%Y-%m-%d").date()
            except ValueError:
                return Response(
                    {"message": "date must be in YYYY-MM-DD format"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            slots = slots.filter(date=date)

        if not slots.exists():
            return Response({"message": "No available slots found"})

        serializer = AvailableSlotSerializer(slots, many=True)

        return Response(serializer.data)


def generate_slots(doctor, date):
    # this code will create 30 minute slots between doctor's in_time and out_time

    created = []

    # doctors in and out time is in time format only
    # and we cant perform calculations on time so
    # here we converted the time to datetime
    current = datetime.combine(date, doctor.in_time)
    closing = datetime.combine(date, doctor.out_time)

    while current < closing:
        slot_start = current.time()
        slot_end = (current + timedelta(minutes=30)).time()

        # skip if this slot already exists
        already_exists = Slot.objects.filter(
            doctor=doctor, date=date, start_time=slot_start
        ).exists()

        if not already_exists:
            slot = Slot.objects.create(
                doctor=doctor, date=date, start_time=slot_start, end_time=slot_end
            )
            created.append(slot)

        current = current + timedelta(minutes=30)

    return created


class GenerateSlotsAPIView(APIView):

    def post(self, request):
        doctor_id = request.data.get("doctor_id")
        start_str = request.data.get("start_date")
        end_str = request.data.get("end_date")

        if not doctor_id or not start_str or not end_str:
            return Response(
                {"message": "doctor_id, start_date and end_date are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        doctor = Doctor.objects.filter(pk=doctor_id).first()
        if not doctor:
            return Response(
                {"message": "Doctor not found"}, status=status.HTTP_404_NOT_FOUND
            )

        try:
            start_date = datetime.strptime(start_str, "%Y-%m-%d").date()
            end_date = datetime.strptime(end_str, "%Y-%m-%d").date()
        except ValueError:
            return Response(
                {"message": "dates must be in YYYY-MM-DD format"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if start_date < timezone.localdate():
            return Response(
                {"message": "start_date cannot be in the past"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if end_date < start_date:
            return Response(
                {"message": "end_date must be on or after start_date"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # limit the range so one request can't create thousands of slots
        if (end_date - start_date).days > 30:
            return Response(
                {"message": "You can generate slots for at most 31 days "},
                status=status.HTTP_400_BAD_REQUEST,
            )
        days = []
        current = start_date

        while current <= end_date:
            created = generate_slots(doctor, current)
            days.append({"date": str(current), "slots_created": len(created)})
            current = current + timedelta(days=1)

        total = sum(day["slots_created"] for day in days)

        if total == 0:
            return Response({"message": "Slots already generated for these dates."})

        return Response(
            {
                "message": f"{total} slots generated",
                "doctor": doctor.name,
                "days": days,
            },
            status=status.HTTP_201_CREATED,
        )


import requests
from django.shortcuts import render

API_URL = "http://127.0.0.1:8000/api/"


def home(request):

    doctors = []
    slots = []

    doctor_id = request.GET.get("doctor_id")
    selected_date = request.GET.get("date")

    message = None
    message_type = None

    # Fetch doctors from Doctor API
    try:
        response = requests.get(API_URL + "doctors/", timeout=5)

        if response.status_code == 200:
            doctors = response.json()

    except requests.RequestException:
        message = "Unable to connect to Doctor API."
        message_type = "error"

    # Check selected doctor
    for doctor in doctors:
        doctor["is_selected"] = str(doctor["doctor_id"]) == str(doctor_id)

    # Fetch available slots
    if doctor_id and selected_date:

        try:
            response = requests.get(
                API_URL + "slots/available/",
                params={"doctor_id": doctor_id, "date": selected_date},
                timeout=5,
            )

            if response.status_code == 200:

                data = response.json()

                if isinstance(data, list):
                    slots = data
                else:
                    message = data.get("message", "No available slots found.")
                    message_type = "error"

            else:
                data = response.json()
                message = data.get("message", "Unable to fetch available slots.")
                message_type = "error"

        except requests.RequestException:
            message = "Unable to connect to Available Slots API."
            message_type = "error"

    return render(
        request,
        "index.html",
        {
            "doctors": doctors,
            "slots": slots,
            "doctor_id": doctor_id,
            "selected_date": selected_date,
            "message": message,
            "message_type": message_type,
        },
    )


def book_appointment(request):

    if request.method != "POST":
        return home(request)

    patient_id = request.POST.get("patient_id")
    slot_id = request.POST.get("slot_id")

    doctor_id = request.POST.get("doctor_id")
    selected_date = request.POST.get("date")

    message = None
    message_type = None

    # Validate form data
    if not patient_id or not slot_id:

        message = "Please provide Patient ID and select a slot."
        message_type = "error"

    else:

        try:
            # Call Book Appointment API
            response = requests.post(
                API_URL + "appointments/book/",
                json={"patient_id": patient_id, "slot_id": slot_id},
                timeout=5,
            )

            data = response.json()

            if response.status_code == 201:

                message = "Appointment booked successfully!"
                message_type = "success"

            else:

                message = data.get(
                    "message", data.get("detail", "Appointment booking failed.")
                )
                message_type = "error"

        except requests.RequestException:

            message = "Unable to connect to Appointment Booking API."
            message_type = "error"

    # Fetch doctors again
    doctors = []

    try:
        response = requests.get(API_URL + "doctors/", timeout=5)

        if response.status_code == 200:
            doctors = response.json()

    except requests.RequestException:
        pass

    # Maintain selected doctor
    for doctor in doctors:
        doctor["is_selected"] = str(doctor["doctor_id"]) == str(doctor_id)

    # Fetch available slots again
    slots = []

    if doctor_id and selected_date:

        try:
            response = requests.get(
                API_URL + "slots/available/",
                params={"doctor_id": doctor_id, "date": selected_date},
                timeout=5,
            )

            if response.status_code == 200:

                data = response.json()

                if isinstance(data, list):
                    slots = data

        except requests.RequestException:
            pass

    return render(
        request,
        "index.html",
        {
            "doctors": doctors,
            "slots": slots,
            "doctor_id": doctor_id,
            "selected_date": selected_date,
            "message": message,
            "message_type": message_type,
        },
    )


# implementing ModelViewSet() and ReadOnlyModelViewSet()
# full CRUD operations for doctor

class DoctorViewSet(ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    pagination_class = DoctorPagination
    filterset_fields = ["name", "specialization", "experience", "consultation_fee"]

    
from django.core.cache import cache
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

class DoctorViewSet(ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    pagination_class = DoctorPagination
    filterset_fields = [
        "name",
        "specialization",
        "experience",
        "consultation_fee"
    ]

    def list(self, request, *args, **kwargs):

        # 1. Create a unique cache key for the request
        cache_key = f"doctor_list_{request.get_full_path()}"

        # 2. Check whether data exists in cache
        cached_data = cache.get(cache_key)

        if cached_data is not None:
            print("Fetching doctors from cache")
            return Response(cached_data)

        # 3. If cache is empty, execute the original list logic
        print("Fetching doctors from database")

        response = super().list(request, *args, **kwargs)

        # 4. Store the response data for 60 seconds
        cache.set(cache_key, response.data, timeout=60)

        return response



# Full CRUD operations for Patient

class PatientViewSet(ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    pagination_class = PatientPagination
    filterset_fields = ["gender", "blood_group", "age"]

# Full CRUD operations for Appointments

class AppointmentViewSet(ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    pagination_class = AppointmentPagination
    filterset_fields = ["doctor"]

# Full CRUD Operations for Slots

class SlotViewSet(ModelViewSet):
    queryset = Slot.objects.all()
    serializer_class = SlotSerializer
    pagination_class = SlotPagination
    filterset_fields = ["date", "is_booked"]

