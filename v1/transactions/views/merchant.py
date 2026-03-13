import base64
import binascii

from django.http import JsonResponse
from drf_yasg.utils import swagger_auto_schema
from rest_framework import response
from rest_framework.exceptions import ValidationError
from rest_framework.viewsets import ViewSet
from rest_framework.permissions import AllowAny

from core import settings
from transactions.models import TransactionStatus
from v1.transactions.serializers.click import ClickPrepareCompleteSerializer
from v1.transactions.services.click.load import transaction_load
from v1.transactions.services.click.webhook import webhook_error

from v1.transactions.services.payme import merchant as payme_merchant
from v1.transactions.services.exceptions import PermissionDenied, MethodNotFound


class MerchantPaymeView(ViewSet):
    authentication_classes = []
    permission_classes = (AllowAny, )

    def post(self, request, *args, **kwargs):
        password = request.META.get("HTTP_AUTHORIZATION")

        if self.authorize(password):
            incoming_data: dict = request.data
            incoming_method: str = incoming_data.get("method")
            print(incoming_method)
            try:
                payme_method = self.get_method_by_name(incoming_method)
            except ValidationError:
                raise MethodNotFound()
            else:
                data = payme_method(params=incoming_data.get("params"), _id=incoming_data.get("id"))
                return response.Response(data=data, status=200)

    @staticmethod
    def get_method_by_name(incoming_method: str):

        availablmethod: dict = {
            "GetStatement": payme_merchant.PaymeMerchantService.GetStatement,
            "CheckTransaction": payme_merchant.PaymeMerchantService.CheckTransaction,
            "CreateTransaction": payme_merchant.PaymeMerchantService.CreateTransaction,
            "CancelTransaction": payme_merchant.PaymeMerchantService.CancelTransaction,
            "PerformTransaction": payme_merchant.PaymeMerchantService.PerformTransaction,
            "CheckPerformTransaction": payme_merchant.PaymeMerchantService.CheckPerformTransaction,
        }

        try:
            marchant_method = availablmethod[incoming_method]
        except Exception as e:
            print(e)
            raise MethodNotFound(f"Unavailable method: {incoming_method}")
        else:
            return marchant_method()

    @staticmethod
    def authorize(password: str):
        is_payme: bool = False

        if not isinstance(password, str):
            raise PermissionDenied("Request from an unauthorized sourse!")

        password = password.split()[-1]

        try:
            password = base64.b64decode(password).decode("utf-8")
        except (binascii.Error, UnicodeDecodeError):
            raise PermissionDenied("Error when authorize request to merchant!")

        merchant_key = password.split(":")[-1]
        if merchant_key == settings.PAYME.get("key"):
            is_payme = True

        if not is_payme:
            raise PermissionDenied("Unavailable data for unauthorized users!")

        return is_payme


class MerchantClickViewSet(ViewSet):
    authentication_classes = []
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=ClickPrepareCompleteSerializer)
    def prepare_click(self, request, *args, **kwargs):
        transaction_uuid = request.data.get("merchant_trans_id", None)
        result = webhook_error(request)
        print(request.data)

        transaction = transaction_load(transaction_uuid)

        if result['error'] == "0":
            transaction.status = TransactionStatus.WAITING
            transaction.save()

        result['click_trans_id'] = request.data.get("click_trans_id", None)
        result['merchant_trans_id'] = request.data.get("merchant_trans_id", None)
        result['merchant_prepare_id'] = request.data.get("merchant_trans_id", None)
        result['merchant_confirm_id'] = request.data.get("merchant_trans_id", None)
        print(result)

        return JsonResponse(result)

    @swagger_auto_schema(request_body=ClickPrepareCompleteSerializer)
    def complete_click(self, request, *args, **kwargs):
        transaction__uuid = request.data.get("merchant_trans_id", None)
        transaction = transaction_load(transaction__uuid)
        result = webhook_error(request)

        if request.data.get("error", None) is not None and int(request.data.get("error", None)) < 0:
            transaction.status = TransactionStatus.REJECTED
            transaction.save()

        if result['error'] == 0:
            transaction.status = TransactionStatus.CONFIRMED
            transaction.save()

        result['click_trans_id'] = request.data.get('click_trans_id', None)
        result['merchant_trans_id'] = request.data.get('merchant_trans_id', None)
        result['merchant_prepare_id'] = request.data.get('merchant_trans_id', None)
        result['merchant_confirm_id'] = request.data.get('merchant_prepare_id', None)

        return JsonResponse(result)
