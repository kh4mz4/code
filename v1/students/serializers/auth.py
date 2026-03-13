from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from students.models import Students


class StudentLoginSerializer(serializers.Serializer):
    login = serializers.CharField()
    password = serializers.CharField()


class RefreshTokenSerializer(serializers.Serializer):
    refresh_token = serializers.CharField()


class StudentLoginDataSerializer(serializers.ModelSerializer):
    access_token = serializers.SerializerMethodField()
    refresh_token = serializers.SerializerMethodField()

    class Meta:
        model = Students
        fields = [
            "phone_number",
            "email",

            "refresh_token",
            "access_token",
        ]

    def get_access_token(self, obj):
        try:
            refresh_token = RefreshToken.for_user(obj)
            access_token = refresh_token.access_token
            access_token['student_id'] = obj.id
            return str(access_token)
        except Exception as e:
            print(e)
            return None

    def get_refresh_token(self, obj):
        try:
            refresh_token = RefreshToken.for_user(obj)
            refresh_token['student_id'] = obj.id
            return str(refresh_token)
        except Exception as e:
            print(e)
            return None


class GoogleSerializer(serializers.Serializer):
    token = serializers.CharField()
