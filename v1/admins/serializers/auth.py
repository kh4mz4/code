import datetime
import re
import jwt
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.serializers import TokenObtainSerializer

from staffs.models import Staff
from v1.admins.services import exceptions


class AdminAuthSerializer(TokenObtainSerializer):
    username_field = "login"
    login = serializers.CharField()
    password = serializers.CharField()

    def staff_obj(self, login):
        email_regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        phone_regex = r"^\+?\d{9,15}$"

        if not (re.match(email_regex, login) or re.match(phone_regex, login)):
            raise exceptions.LoginValidationException()

        try:
            if re.match(email_regex, login):
                staff = Staff.objects.get(email=login)
            else:
                staff = Staff.objects.get(phone=login)
        except Staff.DoesNotExist:
            raise exceptions.LoginDoesNotExistException()
        if not staff.is_active:
            raise exceptions.StaffNotActiveException()
        return staff

    def get_data(self, staff):

        data = dict()
        permission = [""]
        permission_token = jwt.encode({"data": permission}, "secret", algorithm="HS256")
        refresh_token = RefreshToken.for_user(staff)

        refresh_token['permission'] = permission

        access_token = refresh_token.access_token
        access_token['permission'] = permission
        access_token['staff_key'] = str(staff.uuid)

        data['refresh_token'] = str(refresh_token)
        data['access_token'] = str(access_token)
        data['permission'] = permission_token
        data['staff_id'] = staff.id
        # del data['user_id']

        try:
            staff.last_login = datetime.datetime.now()
            staff.save()
        except Exception as error:
            print("staff last login save error:", error)

        return data

    def validate(self, attrs):
        login = attrs.get("login")
        password = attrs.get("password")

        staff = self.staff_obj(login)

        if not staff.check_password(password):
            raise exceptions.PasswordIncorrectException()

        if not staff.role:
            raise exceptions.StaffRoleNotAssignedException()
        elif staff.role.is_teacher:
            raise exceptions.AuthNotTeacherException()

        try:
            return self.get_data(staff)

        except Exception as auth_error:
            raise exceptions.AuthException(auth_error)


class TeacherAuthSerializer(AdminAuthSerializer):

    def validate(self, attrs):
        login = attrs.get("login")
        password = attrs.get("password")

        staff = self.staff_obj(login)

        if not staff.check_password(password):
            raise exceptions.PasswordIncorrectException()

        if not staff.role:
            raise exceptions.StaffRoleNotAssignedException()
        elif not staff.role.is_teacher:
            raise exceptions.AuthNotAdminException()

        try:
            data = self.get_data(staff)
            return data
        except Exception as auth_error:
            raise exceptions.AuthException(auth_error)
