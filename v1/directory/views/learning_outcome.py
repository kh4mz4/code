from drf_yasg.utils import swagger_auto_schema

from courses.models import LearningOutcome
from core.services.base import BaseAdminViewSet
from shared.rest_framework.paging import BasePagination
from v1.directory.serializers import learning_outcome as learning_outcome_serializer
from core.utils.response import SuccessCreatedResponse, SuccessUpdateResponse, LearningOutcomeDoesNotExistResponse, \
    SuccessGetResponse, SuccessDeleteResponse


class AdminLearningOutcomeViewSet(BaseAdminViewSet, BasePagination):

    @swagger_auto_schema(request_body=learning_outcome_serializer.LearningOutcomeCreateSerializer)
    def create_learning_outcome(self, request, *args, **kwargs):
        serialize = learning_outcome_serializer.LearningOutcomeCreateSerializer(data=request.data)
        if serialize.is_valid(raise_exception=True):
            serialize.save()
            return SuccessCreatedResponse.response(serialize.data)

    @swagger_auto_schema(request_body=learning_outcome_serializer.LearningOutcomeUpdateSerializer)
    def update_learning_outcome(self, request, *args, **kwargs):
        if learning_outcome_id := kwargs.get("learning_outcome_id"):
            try:
                learning_outcome = LearningOutcome.objects.get(id=learning_outcome_id)
            except LearningOutcome.DoesNotExist:
                return LearningOutcomeDoesNotExistResponse.response()
            else:
                serializer = learning_outcome_serializer.LearningOutcomeUpdateSerializer(
                    data=request.data, instance=learning_outcome, context={"request": self.request})
                if serializer.is_valid(raise_exception=True):
                    serializer.save()
                    return SuccessUpdateResponse.response(serializer.data)
        else:
            return LearningOutcomeDoesNotExistResponse.response()

    @swagger_auto_schema(responses={200: learning_outcome_serializer.LearningOutcomeUpdateSerializer(many=True)})
    def get_learning_outcome(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            try:
                learning_outcomes = LearningOutcome.objects.filter(course__unique_uuid=course_uuid)
            except LearningOutcome.DoesNotExist:
                return LearningOutcomeDoesNotExistResponse.response()
            else:
                page_queryset = self.paginate_queryset(learning_outcomes, request)
                serializer = learning_outcome_serializer.LearningOutcomeUpdateSerializer(page_queryset, many=True)
                data = self.get_paginated_response(serializer.data)
                return SuccessGetResponse.response(data)
        else:
            return LearningOutcomeDoesNotExistResponse.response()

    def delete_learning_outcome(self, request, *args, **kwargs):
        if learning_outcome_id := kwargs.get("learning_outcome_id"):
            try:
                learning_outcome = LearningOutcome.objects.get(id=learning_outcome_id)
            except LearningOutcome.DoesNotExist:
                return LearningOutcomeDoesNotExistResponse.response()
            else:
                learning_outcome.delete()
                return SuccessDeleteResponse.response()
        else:
            return LearningOutcomeDoesNotExistResponse.response()
