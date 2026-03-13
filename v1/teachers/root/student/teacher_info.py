from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.teachers.views import teacher_info


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    # register and check for email
    path("get_teacher_course_detail/<uuid:teacher_uuid>/", teacher_info.GetTeacherInfoView.as_view({"get": "get_teacher_course_detail"}),
         name="student_get_teacher_course_detail"),
    path("get_teacher_course/<uuid:teacher_uuid>/", teacher_info.GetTeacherInfoView.as_view({"get": "get_teacher_course"}),
         name="student_get_teacher_course"),
]

