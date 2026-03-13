import datetime
from django.core.cache import cache
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

from core.utils import response
from students.models import Students
from core.services.base import BaseStudentViewSet
from v1.students.serializers import profile as profile_serializer
from v1.students.views.register import SendOTPViewSet


class StudentProfileViewSet(BaseStudentViewSet):

    @swagger_auto_schema(request_body=profile_serializer.StudentUpdatePasswordSerializer)
    def update_password(self, request, *args, **kwargs):
        serializer = profile_serializer.StudentUpdatePasswordSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            student = self.request.student
            last_password = serializer.validated_data.get("last_password")
            password = serializer.validated_data.get("password")
            if student.check_password(last_password):

                student.set_password(password)
                student.save()
                return response.SuccessGetResponse.response()
            else:
                return

    @swagger_auto_schema(request_body=profile_serializer.StudentUpdatePhoneNumberSerializer)
    def update_phone_number(self, request, *args, **kwargs):
        serializer = profile_serializer.StudentUpdatePhoneNumberSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            phone_number = serializer.validated_data.get("phone_number")
            student = self.request.student
            code = "123456"
            if Students.objects.filter(phone_number=phone_number):
                return response.ErrorResponse.response()
            else:
                date = datetime.datetime.now() + datetime.timedelta(minutes=2)
                data = {
                    "last_phone_number": student.phone_number,
                    "new_phone_number": phone_number,
                    "date": date,
                    "count": 1,
                    "code": code
                }
                cache.set(f"{student.uuid}_phone", data, 120)
                return response.SuccessUpdateResponse.response()

    @swagger_auto_schema(request_body=profile_serializer.StudnentCheckOTPSerializer)
    def check_otp_phone_number(self, request):
        serializer = profile_serializer.StudnentCheckOTPSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            code = serializer.validated_data.get("code")

            student = self.request.student

            if cache_data := cache.get(f"{student.uuid}_phone"):
                cache_code = cache_data.get("code")
                if code == cache_code:
                    phone_number = cache_data.get("new_phone_number")
                    if Students.objects.filter(phone_number=phone_number):
                        return response.ErrorResponse.response()
                    else:
                        student.phone_number = phone_number
                        student.save()
                        return response.SuccessGetResponse.response()
                else:
                    return response.ErrorResponse.response()
            else:
                return response.ErrorResponse.response()

    @swagger_auto_schema(request_body=profile_serializer.StudentUpdateEmailSerializer)
    def update_email(self, request, *args, **kwargs):
        serializer = profile_serializer.StudentUpdateEmailSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            email = serializer.validated_data.get("email")
            student = self.request.student
            code = "123456"
            if Students.objects.filter(email=email):
                return response.ErrorResponse.response()
            else:

                date = datetime.datetime.now() + datetime.timedelta(minutes=2)
                data = {
                    "last_email": student.email,
                    "new_email": email,
                    "date": date,
                    "count": 1,
                    "code": code
                }
                cache.set(f"{student.uuid}_email", data, 120)
                return response.SuccessUpdateResponse.response()

    @swagger_auto_schema(request_body=profile_serializer.StudnentCheckOTPSerializer)
    def check_otp_email(self, request, *args, **kwargs):
        serializer = profile_serializer.StudnentCheckOTPSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            code = serializer.validated_data.get("code")
            student = self.request.student
            if cache_data := cache.get(f"{student.uuid}_email"):
                cache_code = cache_data.get("code")
                if code == cache_code:
                    email = cache_data.get("new_email")
                    if Students.objects.filter(email=email):
                        return response.ErrorResponse.response()
                    else:
                        student.email = email
                        student.save()
                        return response.SuccessGetResponse.response()
                else:
                    return response.ErrorResponse.response()

    @swagger_auto_schema(response={200: profile_serializer.StudentProfileDataSerializer(many=False)})
    def get_profile_data(self, request, *args, **kwargs):
        data = profile_serializer.StudentProfileDataSerializer(self.request.student, many=False,
                                                               context={"request": self.request}).data
        return response.SuccessGetResponse.response(data)

    @swagger_auto_schema(request_body=profile_serializer.StudentUpdateAvatarSerializer)
    def update_avatar(self, request, *args, **kwargs):
        student = self.request.student
        serializer = profile_serializer.StudentUpdateAvatarSerializer(data=request.data, instance=student,
                                                                      context={"request": self.request})
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return response.SuccessGetResponse.response(serializer.data)

    @swagger_auto_schema(request_body=profile_serializer.StudentUpdateFullNameSerializer)
    def update_full_name(self, request, *args, **kwargs):
        student = self.request.student
        serializer = profile_serializer.StudentUpdateFullNameSerializer(data=request.data, instance=student,
                                                                        context={"request": self.request})
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return response.SuccessGetResponse.response(serializer.data)


class StudentProfileOTPViewSet(BaseStudentViewSet, SendOTPViewSet):

    def get_opt_time_for_email(self, request, *args, **kwargs):
        student = request.student
        if data := cache.get(f"{student.uuid}_email", None):
            return response.SuccessGetResponse.response(data.get("date"))
        else:
            return response.NoTimeResponse.response()

    def get_otp_time_for_phone(self, request, *args, **kwargs):
        student = request.student
        if data := cache.get(f"{student.uuid}_phone", None):
            return response.SuccessGetResponse.response(data.get("date"))
        else:
            return response.NoTimeResponse.response()

    @swagger_auto_schema(manual_parameters=[
            openapi.Parameter("type", openapi.IN_QUERY, description="type", type=openapi.TYPE_STRING)
    ])
    def refresh_sms_code(self, request, *args, **kwargs):
        _type = self.request.query_params.get("type")
        student = request.student
        if cache_data := cache.get(f"{student.uuid}_{_type}"):

            if cache_data.get("count") == 1:
                date = datetime.datetime.now() + datetime.timedelta(minutes=5)
                cache_data['date'] = date
            elif cache_data.get("count") == 2:
                date = datetime.datetime.now() + datetime.timedelta(minutes=5)
                cache_data['date'] = date
            elif cache_data.get("count") == 3:
                date = datetime.datetime.now() + datetime.timedelta(minutes=5)
                cache_data['date'] = date
            else:
                return response.StudentTooManyAttemptsResponse.response()

            count = cache_data.get("count") + 1

            code = "123456"

            if _type == "phone":
                cache_data["count"] = count
                login = cache_data.get("new_phone_number")
                return self.send_for_sms(cache_data, login, code, date)
            else:
                cache_data["count"] = count
                login = cache_data.get("new_email")
                return self.send_for_email(cache_data, login, code, date)
        else:
            return
