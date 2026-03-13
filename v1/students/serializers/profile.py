from rest_framework import serializers

from students.models import Students


class StudentUpdatePasswordSerializer(serializers.ModelSerializer):
    last_password = serializers.CharField(write_only=True)

    class Meta:
        model = Students
        fields = [
            "password",
            "last_password",
        ]


class StudentUpdateEmailSerializer(serializers.Serializer):
    email = serializers.EmailField()


class StudentUpdatePhoneNumberSerializer(serializers.Serializer):
    phone_number = serializers.CharField()


class StudnentCheckOTPSerializer(serializers.Serializer):
    code = serializers.CharField()


class StudentProfileDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = Students
        fields = [
            "avatar",
            "email",
            "phone_number",
            "full_name",
        ]


class StudentUpdateAvatarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Students
        fields = [
            "avatar"
        ]


class StudentUpdateFullNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Students
        fields = [
            "full_name"
        ]
