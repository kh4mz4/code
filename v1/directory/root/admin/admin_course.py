from django.urls import path

from v1.directory.views.courses import AdminCourseViewSet

urlpatterns = [
    path("create_course/", AdminCourseViewSet.as_view({"post": "create_course"}), name="create_course"),
    path("update_course/", AdminCourseViewSet.as_view({"patch": "update_course"}), name="update_course"),

]
