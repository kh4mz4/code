from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.transactions.views import payment


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),

    path("buy_course/", payment.StudentBuyCourseViewSet.as_view({"post": "buy_course"}),
         name="buy_course"),
]
