from rest_framework import serializers
from .models import Doctor, Patient, Slot, Appointment


class DoctorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Doctor
        fields = "__all__"

    def validate(self, attributes):
        in_time = attributes.get("in_time")
        out_time = attributes.get("out_time")

        if out_time <= in_time:
            raise serializers.ValidationError("Out_time must be after in_time.")

        return attributes


class PatientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Patient
        fields = "__all__"


class SlotSerializer(serializers.ModelSerializer):

    class Meta:
        model = Slot
        fields = "__all__"


class AppointmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Appointment
        fields = "__all__"


class AvailableSlotSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source="doctor.name", read_only=True)
    specialization = serializers.CharField(
        source="doctor.specialization", read_only=True
    )

    class Meta:
        model = Slot
        fields = [
            "slot_id",
            "doctor",
            "doctor_name",
            "specialization",
            "date",
            "start_time",
            "end_time",
        ]
