from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.students.views import student_save_course


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    path("save_course/", student_save_course.StudentSaveCourseViewSet.as_view({"post": "save_course"}),
         name="save_course"),
    path("get_save_course/", student_save_course.StudentSaveCourseViewSet.as_view({"get": "get_save_course"}),
         name="get_save_course"),
]
