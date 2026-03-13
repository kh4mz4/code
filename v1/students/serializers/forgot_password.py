from rest_framework import serializers


class SendUrlSerializer(serializers.Serializer):
    login = serializers.CharField()


class NewPasswordSerializer(serializers.Serializer):
    key = serializers.CharField()
    password = serializers.CharField()
