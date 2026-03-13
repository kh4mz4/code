from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.admins.views.staff import StaffViewSet

router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    path("create_staff/", StaffViewSet.as_view({"post": "create_staff"}), name="create_staff"),
]
