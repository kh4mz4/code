from rest_framework import serializers

from directory.models import Category


class CategoryCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "unique_uuid",
            "name",
            "category",
            "is_active",
            "unique_name",
            "teg",
        ]

    def validate(self, attrs):

        return attrs


class CategoryGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "unique_uuid",
            "name",
            "category",
            "is_active",
            "unique_name",
            "teg",
        ]


class CategoryDataSerializer(serializers.ModelSerializer):
    category = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = [
            "unique_uuid",
            "name",
            "category",
            "teg",
        ]

    def get_category(self, obj):
        if obj.category:
            return CategoryDataSerializer(obj.category, many=False).data
        else:
            return None
