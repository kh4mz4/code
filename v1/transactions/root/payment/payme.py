from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.transactions.views import merchant


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),

    path("merchant/", merchant.MerchantPaymeView.as_view({"post": "post"}),
         name="buy_course"),
]
