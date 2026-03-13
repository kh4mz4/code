from rest_framework import serializers

from directory.models import Teg


class TegCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teg
        fields = [
            "name",
        ]


class TegGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teg
        fields = [
            "id",
            "name",
            "uuid",
        ]


class TagsDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teg
        fields = [
            "uuid",
            "name"
        ]
