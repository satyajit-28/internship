from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .serializers import UserSerializer
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password
from django.utils import timezone
from django.db import transaction
from django.core.cache import cache

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from .models import EmailOTP
from .serializers import RegisterSerializer
from .utils import generate_and_send_otp

from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomTokenObtainPairSerializer

User = get_user_model()


class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)

        return Response(
            {"message": "Authentication successful", "user": serializer.data}
        )


class RegisterView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():

            user = serializer.save()

            try:
                generate_and_send_otp(user)
            except Exception as e:
                print("EMAIL ERROR:", repr(e))

                user.delete()

                return Response(
                    {"error": str(e)}, status=status.HTTP_503_SERVICE_UNAVAILABLE
                )

            return Response(
                {
                    "message": "Registration successful. OTP sent to your email.",
                    "email": user.email,
                },
                status=status.HTTP_201_CREATED,
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VerifyOTPView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        email = request.data.get("email")
        otp = request.data.get("otp")

        if not email or not otp:
            return Response(
                {"error": "Email and OTP are required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if not str(otp).isdigit() or len(str(otp)) != 6:
            return Response(
                {"error": "OTP must contain 6 digits."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            return Response(
                {"error": "Invalid email or OTP."}, status=status.HTTP_400_BAD_REQUEST
            )

        if user.is_verified:
            return Response(
                {"message": "Email is already verified."}, status=status.HTTP_200_OK
            )

        otp_record = (
            EmailOTP.objects.filter(user=user, is_used=False)
            .order_by("-created_at")
            .first()
        )

        if not otp_record:
            return Response(
                {"error": "No active OTP found. Request a new OTP."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if otp_record.expires_at <= timezone.now():
            otp_record.is_used = True
            otp_record.save(update_fields=["is_used"])

            return Response(
                {"error": "OTP expired. Request a new OTP."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if otp_record.attempts >= 5:
            otp_record.is_used = True
            otp_record.save(update_fields=["is_used"])

            return Response(
                {"error": "Maximum OTP attempts exceeded. Request a new OTP."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )

        if not check_password(str(otp), otp_record.otp_hash):

            otp_record.attempts += 1
            otp_record.save(update_fields=["attempts"])

            return Response(
                {"error": "Incorrect OTP."}, status=status.HTTP_400_BAD_REQUEST
            )

        with transaction.atomic():

            otp_record.is_used = True
            otp_record.save(update_fields=["is_used"])

            user.is_verified = True
            user.is_active = True
            user.save(update_fields=["is_verified", "is_active"])

        return Response(
            {"message": "Email verified successfully. You can now log in."},
            status=status.HTTP_200_OK,
        )


class ResendOTPView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        email = request.data.get("email")

        if not email:
            return Response(
                {"error": "Email is required."}, status=status.HTTP_400_BAD_REQUEST
            )

        try:
            user = User.objects.get(email__iexact=email)
        except User.DoesNotExist:
            return Response(
                {"error": "Account not found."}, status=status.HTTP_404_NOT_FOUND
            )

        if user.is_verified:
            return Response(
                {"message": "Email is already verified."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        now = timezone.now()

        recent_otps = EmailOTP.objects.filter(
            user=user, created_at__gte=now - timezone.timedelta(hours=1)
        )

        # Maximum 3 OTP requests per hour
        if recent_otps.count() >= 3:
            return Response(
                {"error": "OTP request limit reached. Try again later."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )

        latest_otp = recent_otps.order_by("-created_at").first()

        # Wait at least 60 seconds before resending
        if latest_otp and (now - latest_otp.created_at).total_seconds() < 60:
            return Response(
                {"error": "Please wait 60 seconds before requesting another OTP."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )

        try:
            generate_and_send_otp(user)
        except Exception:
            return Response(
                {"error": "Unable to send OTP. Try again later."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        return Response(
            {"message": "A new OTP has been sent to your email."},
            status=status.HTTP_200_OK,
        )


class CustomTokenObtainPairView(TokenObtainPairView):

    serializer_class = CustomTokenObtainPairSerializer
