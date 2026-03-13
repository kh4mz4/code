from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.transactions.views import transaction


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),

    path("get_table/", transaction.TransactionViewSet.as_view({"get": "get_table"}),
         name="get_table"),
    path("get_detail/<uuid:transaction_uuid>/", transaction.TransactionViewSet.as_view({"get": "get_detail"}),
         name="get_detail"),
]
