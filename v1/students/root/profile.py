from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.students.views import profile


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    path("update_password/", profile.StudentProfileViewSet.as_view({"post": "update_password"}),
         name="update_password"),

    path("update_phone_number/", profile.StudentProfileViewSet.as_view({"post": "update_phone_number"}),
         name="update_phone_number"),
    path("check_otp_phone_number/", profile.StudentProfileViewSet.as_view({"post": "check_otp_phone_number"}),
         name="check_otp_phone_number"),

    path("update_email/", profile.StudentProfileViewSet.as_view({"post": "update_email"}),
         name="update_email"),
    path("check_otp_email/", profile.StudentProfileViewSet.as_view({"post": "check_otp_email"}),
         name="check_otp_email"),

    path("get_profile_data/", profile.StudentProfileViewSet.as_view({"get": "get_profile_data"}),
         name="get_profile_data"),
    path("update_avatar/", profile.StudentProfileViewSet.as_view({"post": "update_avatar"}),
         name="update_avatar"),
    path("update_full_name/", profile.StudentProfileViewSet.as_view({"post": "update_full_name"}),
         name="update_full_name"),

    path("get_opt_time_for_email/", profile.StudentProfileOTPViewSet.as_view({"get": "get_opt_time_for_email"}),
         name="get_opt_time_for_email"),
    path("get_otp_time_for_phone/", profile.StudentProfileOTPViewSet.as_view({"get": "get_otp_time_for_phone"}),
         name="get_otp_time_for_phone"),
    path("refresh_sms_code/", profile.StudentProfileOTPViewSet.as_view({"get": "refresh_sms_code"}),
         name="refresh_sms_code"),

]
