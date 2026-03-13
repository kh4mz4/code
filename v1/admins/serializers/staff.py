from rest_framework import serializers

from staffs.models import Staff
from v1.admins.services import exceptions


class StaffCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Staff
        fields = [
            "email",
            "role",
            "password",
        ]

    def create(self, validated_data):
        password = validated_data.pop("password")
        staff = super(StaffCreateSerializer, self).create(validated_data)
        if password:
            staff.set_password(password)
            staff.save()
        return staff

    def validate(self, attrs):
        email = attrs.get("email")
        if Staff.objects.filter(email=email):
            raise exceptions.StaffExistException()
        return attrs
