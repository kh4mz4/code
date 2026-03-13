from django.core.cache import cache
from drf_yasg.utils import swagger_auto_schema
from rest_framework.viewsets import ViewSet
from rest_framework.permissions import AllowAny

from core.utils import response
from students.models import Students
from v1.students.serializers import forgot_password
from v1.students.services.forgot_password import forgot_password_for_phone_number, forgot_password_for_email


class ForgotPasswordViewSet(ViewSet):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=forgot_password.SendUrlSerializer)
    def send_url(self, request, *args, **kwargs):
        serializer = forgot_password.SendUrlSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            login = serializer.validated_data.get("login")
            try:
                if str(login).isdigit():
                    student = Students.objects.get(phone_number=login)
                    forgot_password_for_phone_number(student)
                else:
                    student = Students.objects.get(email=login)
                    forgot_password_for_email(student)
            except Students.DoesNotExist:
                return response.StudentEmailDoesNotExistResponse.response()
            else:
                return response.SuccessCreatedResponse.response()

    @swagger_auto_schema(request_body=forgot_password.NewPasswordSerializer)
    def new_password(self, request, *args, **kwargs):
        serializer = forgot_password.NewPasswordSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            key = serializer.validated_data.get("key")

            if cache_data := cache.get(key):
                password = serializer.validated_data.get("password")
                try:
                    student_uuid = cache_data.get("student_uuid")
                    student = Students.objects.get(uuid=student_uuid)
                except Students.DoesNotExist:
                    return response.StudentLoginDoesNotExistResponse.response()
                else:
                    student.set_password(password)
                    student.save()
                return response.SuccessUpdateResponse.response()
            else:
                return response.ErrorResponse.response()
