from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    ProfileView,
    RegisterView,
    VerifyOTPView,
    ResendOTPView,
    CustomTokenObtainPairView,
)

urlpatterns = [
    # JWT authentication
    path("login/", CustomTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # User profile
    path("profile/", ProfileView.as_view(), name="user_profile"),
    # OTP email verification
    path("register/", RegisterView.as_view(), name="register"),
    path("verify-otp/", VerifyOTPView.as_view(), name="verify_otp"),
    path("resend-otp/", ResendOTPView.as_view(), name="resend_otp"),
]
