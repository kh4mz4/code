import datetime

from django.core.cache import cache
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.viewsets import ViewSet
from rest_framework.permissions import AllowAny

from core.utils import response
from students.models import Students
from v1.students.services import exceptions
from v1.students.serializers import register
from v1.students.services.student import StudentEmailDataSerializer, StudentPhoneNumberDataSerializer
from v1.students.services import send_code


class SendOTPViewSet(ViewSet):

    def send_for_sms(self, data, phone_number, code, date):
        language = data.get("language")
        country_code = data.get("country_code")
        if len(phone_number) == 12 and str(phone_number).startswith("998"):
            send_code.send_code_for_phone_number(phone_number, language, code, 2)
        else:
            send_code.send_code_from_global_phone_number(phone_number, code, 2, country_code)

        data['date'] = date
        cache.set(f"{phone_number}", data, 60 * 60 * 4)
        return response.SetOTPPhoneNumberSuccessResponse.response()

    def send_for_email(self, data, email, code, date):
        language = data.get("language")
        send_code.send_code_for_email(email, lang=language, code=code, time=2)
        data['date'] = date
        data['created_date'] = datetime.datetime.now()
        cache.set(f"{email}", data, 60 * 60 * 4)
        return response.SetOTPEmailSuccessResponse.response()


class StudentRegisterViewSet(ViewSet):
    permission_classes = (AllowAny, )
    http_method_names = ["post", "options"]

    @swagger_auto_schema(request_body=register.RegisterForEmailSerializer)
    def register_for_email(self, request, *args, **kwargs):
        serializer = register.RegisterForEmailSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            email = serializer.validated_data.get("email")
            password = serializer.validated_data.get("password")
            language = serializer.validated_data.get("lang")

            code = "123456"

            data = {
                "code": code,
                "password": password,
                "email": email,
                "language": language
            }

            send_code.send_code_for_email(email, lang=language, code=code, time=2)

            if cache.get(f"{email}", None):
                return response.OTPCodeHasBeenResponse.response()
            else:
                date = datetime.datetime.now() + datetime.timedelta(minutes=2)
                data['count'] = 1
                data['date'] = date
                data['created_date'] = datetime.datetime.now()
                cache.set(f"{email}", data, 60 * 60 * 4)
                return response.SetOTPEmailSuccessResponse.response()

    @swagger_auto_schema(request_body=register.RegisterForPhoneNumberSerializer)
    def register_for_phone_number(self, request, *args, **kwargs):
        serializer = register.RegisterForPhoneNumberSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            phone_number = serializer.validated_data.get("phone_number")
            password = serializer.validated_data.get("password")
            language = serializer.validated_data.get("lang")
            country_code = serializer.validated_data.get("country_code")

            code = "123456"

            data = {
                "code": code,
                "password": password,
                "phone_number": phone_number,
                "language": language,
                "country_code": country_code
            }
            if len(phone_number) == 12 and str(phone_number).startswith("998"):
                send_code.send_code_for_phone_number(phone_number, language, code, 2)
            elif str(phone_number).isdigit():
                send_code.send_code_from_global_phone_number(phone_number, code, 2, country_code)
            else:
                return response.PhoneNumberIncorrectResponse.response()

            if not cache.get(f"{phone_number}", None):
                date = datetime.datetime.now() + datetime.timedelta(minutes=2)
                data['count'] = 1
                data['date'] = date
                data['created_date'] = datetime.datetime.now()
                cache.set(f"{phone_number}", data, 60 * 60 * 4)
            return response.SetOTPPhoneNumberSuccessResponse.response()


class StudentCheckOTPCodeViewSet(SendOTPViewSet):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=register.CheckOTPEmailSerializer,
                         responses={200: StudentEmailDataSerializer(many=False)})
    def check_otp_code_for_email(self, request, *args, **kwargs):
        serializer = register.CheckOTPEmailSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            email = serializer.validated_data.get("email")
            code = serializer.validated_data.get("code")
            if data := cache.get(f"{email}"):
                if data.get(f"date") < datetime.datetime.now():
                    return response.StudentSmsCodeTimeOutResponse.response()
                _code = data.get("code")
                if Students.objects.filter(email=email):
                    raise exceptions.StudentEmailExistException()
                if code == _code:
                    lang = data.get("language")
                    pwd = data.get("password")
                    student = Students(
                        email=email, username=None, phone_number=None,
                        google_access_token=None, avatar=None, coin=0,
                        language=lang
                    )
                    student.set_password(pwd)
                    student.save()
                    data = StudentEmailDataSerializer(student, many=False).data
                    return response.StudentCreatedForEmailResponse.response(data)
                else:
                    return response.CheckOTPCodeIncorrectResponse.response()
            else:
                return response.CheckOTPEmailDoesNotExistDataResponse.response()

    @swagger_auto_schema(request_body=register.CheckOTPPhoneNumberSerializer,
                         responses={200: StudentPhoneNumberDataSerializer(many=False)})
    def check_otp_for_phone_number(self, request, *args, **kwargs):
        serializer = register.CheckOTPPhoneNumberSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            phone_number = serializer.validated_data.get("phone_number")
            code = serializer.validated_data.get("code")
            if data := cache.get(f"{phone_number}", None):
                if data.get(f"date") < datetime.datetime.now():
                    return response.StudentSmsCodeTimeOutResponse.response()
                _code = data.get("code")
                if Students.objects.filter(phone_number=phone_number):
                    raise exceptions.StudentPhoneNumberExistException()

                if code == _code:
                    lang = data.get("language")
                    pwd = data.get("password")
                    student = Students(
                        email=None, username=None, phone_number=phone_number,
                        google_access_token=None, avatar=None, coin=0,
                        language=lang
                    )
                    student.set_password(pwd)
                    student.save()
                    data = StudentPhoneNumberDataSerializer(student, many=False).data
                    return response.StudentCreatedForPhoneNumberResponse.response(data)
                else:
                    return response.CheckOTPCodeIncorrectResponse.response()
            else:
                return response.CheckOTPDoesNotExistDataResponse.response()

    @swagger_auto_schema(manual_parameters=[
            openapi.Parameter("login", openapi.IN_QUERY, description="login", type=openapi.TYPE_STRING)
    ])
    def get_time(self, request, *args, **kwargs):
        login = self.request.query_params.get("login", None)
        if data := cache.get(f"{login}", None):
            return response.SuccessGetResponse.response(data.get("date"))
        else:
            return response.NoTimeResponse.response()

    @swagger_auto_schema(request_body=register.RefreshOTPCodeSerializer)
    def refresh_sms_code(self, request, *args, **kwargs):
        serializer = register.RefreshOTPCodeSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            login = serializer.validated_data.get("login")
            if data := cache.get(f"{login}"):
                if data.get("date") > datetime.datetime.now():
                    return response.StudentSmsCodeHaveTimeResponse.response()
                else:
                    code = "123456"

                    if data.get("count") == 1:
                        date = datetime.datetime.now() + datetime.timedelta(minutes=5)
                        data['date'] = date
                    elif data.get("count") == 2:
                        date = datetime.datetime.now() + datetime.timedelta(minutes=15)
                        data['date'] = date
                    elif data.get("count") == 3:
                        date = datetime.datetime.now() + datetime.timedelta(minutes=30)
                        data['date'] = date
                    else:
                        return response.StudentTooManyAttemptsResponse.response()

                    count = data.get("count") + 1

                    if str(login).isdigit():
                        data["count"] = count
                        return self.send_for_sms(data, login, code, date)
                    else:
                        data["count"] = count
                        return self.send_for_email(data, login, code, date)
            else:
                return response.StudentLoginDoesNotExistResponse.response()
