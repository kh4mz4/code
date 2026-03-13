from django.urls import path

from v1.directory.views import learning_outcome
from v1.directory.views.courses import AdminCourseViewSet, CourseGetViewSet


urlpatterns = [
    path("create_course/", AdminCourseViewSet.as_view({"post": "create_course"}), name="create_course"),
    path("update_course/<uuid:course>/", AdminCourseViewSet.as_view({"patch": "update_course"}), name="update_course"),
    path("get_course/", CourseGetViewSet.as_view({"get": "get_course"}), name="admin_get_course"),
    # learning outcome
    path("create_learning_outcome/", learning_outcome.AdminLearningOutcomeViewSet.as_view(
        {"post": "create_learning_outcome"}),  name="create_learning_outcome"),
    path("update_learning_outcome/<int:learning_outcome_id>/", learning_outcome.AdminLearningOutcomeViewSet.as_view(
        {"patch": "update_learning_outcome"}),  name="update_learning_outcome"),
    path("delete_learning_outcome/<int:learning_outcome_id>/", learning_outcome.AdminLearningOutcomeViewSet.as_view(
        {"delete": "delete_learning_outcome"}),  name="delete_learning_outcome"),
    path("get_learning_outcome/<uuid:course_uuid>/", learning_outcome.AdminLearningOutcomeViewSet.as_view(
        {"get": "get_learning_outcome"}),  name="get_learning_outcome")
]
