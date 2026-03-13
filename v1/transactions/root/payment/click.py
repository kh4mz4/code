from django.urls import path, include
from v1.transactions.views import merchant


urlpatterns = [
    path('click/complete/', merchant.MerchantClickViewSet.as_view({"post": "complete_click"}), name='click-prepare'),
    path('click/prepare/', merchant.MerchantClickViewSet.as_view({"post": "prepare_click"}), name='click-complete'),
]
