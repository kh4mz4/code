from django.urls import path
from rest_framework.routers import DefaultRouter

from v1.admins.views.auth import StaffAuthView, TeacherAuthViewSet

router = DefaultRouter()

urlpatterns = [
    path("admin_login/", StaffAuthView.as_view({"post": "admin_login"}), name="admin_login"),
    path("teacher_login/", TeacherAuthViewSet.as_view({"post": "teacher_login"}), name="teacher_login"),
]
