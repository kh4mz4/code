from rest_framework import serializers

from directory.models import Language
from students.models import Students
from v1.students.services import exceptions


class RegisterForEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()
    lang = serializers.CharField()

    def validate(self, attrs):
        email = attrs.get("email")
        if Students.objects.filter(email=email):
            raise exceptions.StudentEmailExistException()
        return attrs


class RegisterForPhoneNumberSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField()
    lang = serializers.CharField()
    country_code = serializers.CharField(required=False, default=None, allow_null=True)

    def validate(self, attrs):
        phone_number = attrs.get("phone_number")
        if Students.objects.filter(phone_number=phone_number):
            raise exceptions.StudentPhoneExistException()

        return attrs


class CheckOTPEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()
    code = serializers.CharField(max_length=6, min_length=6)


class CheckOTPPhoneNumberSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    code = serializers.CharField(max_length=6, min_length=6)


class RefreshOTPCodeSerializer(serializers.Serializer):
    login = serializers.CharField()
