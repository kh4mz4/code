from rest_framework import serializers


class ClickPrepareCompleteSerializer(serializers.Serializer):
    click_trans_id = serializers.CharField(required=False)
    click_paydoc_id = serializers.CharField(required=False)
    service_id = serializers.CharField(required=False)
    merchant_trans_id = serializers.CharField(required=False)
    amount = serializers.CharField(required=False)
    action = serializers.CharField(required=False)
    error = serializers.CharField(required=False)
    error_note = serializers.CharField(required=False)
