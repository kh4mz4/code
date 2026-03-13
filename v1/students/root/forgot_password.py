from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.students.views import forgot_password


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    path("send_url/", forgot_password.ForgotPasswordViewSet.as_view({"post": "send_url"}),
         name="send_url"),
    path("new_password/", forgot_password.ForgotPasswordViewSet.as_view({"post": "new_password"}),
         name="new_password"),

]
