import secrets
from datetime import timedelta

from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password
from django.utils import timezone

from .models import EmailOTP


def generate_and_send_otp(user):

    # Generate a random 6-digit OTP
    otp = str(secrets.randbelow(900000) + 100000)

    # Hash OTP before storing it
    otp_hash = make_password(otp)

    # OTP expires after 5 minutes
    expires_at = timezone.now() + timedelta(minutes=5)

    # Invalidate previous unused OTPs
    EmailOTP.objects.filter(user=user, is_used=False).update(is_used=True)

    # Save new OTP
    EmailOTP.objects.create(user=user, otp_hash=otp_hash, expires_at=expires_at)

    # Send OTP to user's email
    send_mail(
        subject="Hospital Appointment - Email Verification",
        message=f"""
Hello {user.first_name},

Your email verification OTP is: {otp}

This OTP is valid for 5 minutes.

If you did not request this OTP, please ignore this email.
""",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )

    return True
