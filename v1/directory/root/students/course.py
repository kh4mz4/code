from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.directory.views import courses


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    # register and check for email
    path("get_course/", courses.CourseGetViewSet.as_view({"get": "get_course"}),
         name="student_get_course"),
    path("get_course_detail/<uuid:course_uuid>/", courses.CourseDetailViewSet.as_view({"get": "get_course_detail"}),
         name="student_get_course_detail"),
    path("get_learning_outcome/<uuid:course_uuid>/",
         courses.CourseDetailViewSet.as_view({"get": "get_learning_outcome"}), name="student_get_learning_outcome"),
    path("get_lesson/<uuid:course_uuid>/",
         courses.CourseDetailViewSet.as_view({"get": "get_lesson"}), name="student_get_lesson"),
    path("get_comments/<uuid:course_uuid>/",
         courses.CourseDetailViewSet.as_view({"get": "get_comments"}), name="student_get_comments"),
    path("get_teacher_info/<uuid:course_uuid>/",
         courses.CourseDetailViewSet.as_view({"get": "get_teacher_info"}), name="student_get_teacher_info"),
    path("recommended_course/<uuid:course_uuid>/",
         courses.CourseDetailViewSet.as_view({"get": "recommended_course"}), name="student_recommended_course"),
]
