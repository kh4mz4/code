from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.students.views import register


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    # register and check for email
    path("register_for_email/", register.StudentRegisterViewSet.as_view({"post": "register_for_email"}),
         name="register_for_email"),
    path("check_otp_code_for_email/", register.StudentCheckOTPCodeViewSet.as_view({"post": "check_otp_code_for_email"}),
         name="check_otp_code_for_email"),
    # register and check for phone number
    path("register_for_phone_number/", register.StudentRegisterViewSet.as_view({"post": "register_for_phone_number"}),
         name="register_for_phone_number"),
    path("check_otp_for_phone_number/",
         register.StudentCheckOTPCodeViewSet.as_view({"post": "check_otp_for_phone_number"}),
         name="check_otp_for_phone_number"),

    path("get_time/", register.StudentCheckOTPCodeViewSet.as_view({"get": "get_time"}), name="get_time"),
    path("refresh_sms_code/", register.StudentCheckOTPCodeViewSet.as_view({"post": "refresh_sms_code"}),
         name="refresh_sms_code"),
    path("accounts/", include("allauth.urls")),

]
