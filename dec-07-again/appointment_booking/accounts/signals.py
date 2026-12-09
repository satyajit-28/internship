import logging

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import transaction

logger = logging.getLogger(__name__)

User = get_user_model()


def send_welcome_email(user_id):
    try:
        user = User.objects.get(pk=user_id)

        # Check whether the user is eligible
        if not user.is_verified or not user.is_active:
            return

        if user.welcome_email_sent:
            return

        result = send_mail(
            subject="Welcome to Hospital Appointment System",
            message=f"""
Hello {user.first_name},

Welcome to our Hospital Appointment Booking System!

Your email has been successfully verified.

You can now log in and book your doctor appointments.

Thank you for registering with us.

Regards,
Hospital Appointment Team
""",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )

        if result == 1:
            User.objects.filter(pk=user_id, welcome_email_sent=False).update(
                welcome_email_sent=True
            )

    except Exception:
        logger.exception("Failed to send welcome email to user ID %s", user_id)


@receiver(post_save, sender=User)
def send_welcome_email_on_verification(sender, instance, **kwargs):

    if instance.is_verified and instance.is_active and not instance.welcome_email_sent:
        transaction.on_commit(lambda user_id=instance.pk: send_welcome_email(user_id))
