from rest_framework import serializers


class PaymentCreateSerializer(serializers.Serializer):
    payment_type = serializers.CharField()
    course = serializers.UUIDField()
    promo_code = serializers.CharField(allow_null=True, required=False)
