from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.students.views import auth


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    path("student_login/", auth.StudentAuthView.as_view({"post": "student_login"}), name="student_login"),
    path("refresh_token/", auth.StudentAuthView.as_view({"post": "refresh_token"}), name="student_refresh_token"),
]
