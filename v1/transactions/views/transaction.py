from drf_yasg.utils import swagger_auto_schema

from core.services.base import BaseAdminViewSet
from core.utils import response
from shared.rest_framework.paging import BasePagination
from transactions.models import Transaction
from v1.transactions.filters.transaction import TransactionFilterSet
from v1.transactions.serializers import transaction as transaction_serializers


class TransactionViewSet(BaseAdminViewSet, BasePagination):

    @swagger_auto_schema(responses={200: transaction_serializers.TransactionGetSerializer(many=True)})
    def get_table(self, request, *args, **kwargs):
        queryset = Transaction.objects.all()
        queryset_filter = TransactionFilterSet(self.request.query_params, queryset).qs
        queryset_page = self.paginate_queryset(queryset_filter, request)
        serializer = transaction_serializers.TransactionGetSerializer(queryset_page, many=True,
                                                                      context={"request": self.request})

        return response.SuccessGetResponse.response(serializer.data)

    @swagger_auto_schema(responses={200: transaction_serializers.TransactionDetailSerializer(many=False)})
    def get_detail(self, request, *args, **kwargs):
        if _uuid := kwargs.get("transaction_uuid"):
            try:
                transaction = Transaction.objects.get(transaction_uuid=_uuid)
            except Transaction.DoesNotExist:
                return response
            else:
                serializer = transaction_serializers.TransactionDetailSerializer(transaction, many=False,
                                                                                 context={"request": self.request})

                return response.SuccessGetResponse.response(serializer.data)
        else:
            pass
