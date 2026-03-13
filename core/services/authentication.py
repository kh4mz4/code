import jwt
from rest_framework.exceptions import APIException
from rest_framework_simplejwt.authentication import JWTAuthentication

from core import settings
from staffs.models import Staff
from students.models import Students


class AuthenticationFailed(APIException):
    status_code = 401

    def __init__(self):
        self.detail = {
            "msg": {
                    "uz": "Noto‘g‘ri token",
                    "ru": "Неверный токен",
                    "en": "Invalid token"
                }
        }


class SystemJWTAuthentication(JWTAuthentication):

    def get_user(self, validated_data):
        data = validated_data.payload
        staff_key = data.get("staff_key", None) or data.get("staff_id", None)
        staff_id = data.get("staff_id", None)
        student_key = data.get("student_key", None) or data.get("student_id", None)
        student_id = data.get("student_id", None)
        if staff_key:
            try:
                if staff_id:
                    return Staff.objects.get(id=staff_id, is_active=True)
                else:
                    return Staff.objects.get(uuid=staff_key, is_active=True)
            except Staff.DoesNotExist:
                raise AuthenticationFailed()
        elif student_key:
            try:
                if student_id:
                    return Students.objects.get(id=student_id)
                else:
                    return Students.objects.get(uuid=student_key)
            except Students.DoesNotExist:
                raise AuthenticationFailed()
        else:
            raise AuthenticationFailed()

