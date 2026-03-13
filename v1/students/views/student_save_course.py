from drf_yasg.utils import swagger_auto_schema

from courses.models import Course
from students.models import StudentSaveCourse
from core.services.base import BaseStudentViewSet
from core.utils.response import SuccessUpdateResponse, SuccessGetResponse
from v1.students.serializers import student_save_course
from shared.rest_framework.paging import BasePagination


class StudentSaveCourseViewSet(BaseStudentViewSet, BasePagination):

    @swagger_auto_schema(request_body=student_save_course.StudentSaveCourseSerializer)
    def save_course(self, request, *args, **kwargs):
        serializer = student_save_course.StudentSaveCourseSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            student = self.request.student
            course = serializer.validated_data.get("course")
            is_save = serializer.validated_data.get("is_save")
            if is_save:
                StudentSaveCourse.objects.get_or_create(student=student, course=course)
            else:
                try:
                    student = StudentSaveCourse.objects.get(student=student, course=course)
                except StudentSaveCourse.DoesNotExist:
                    return SuccessUpdateResponse.response()
                else:
                    student.delete()
                    return SuccessUpdateResponse.response()
            return SuccessUpdateResponse.response()

    @swagger_auto_schema(responses={200: student_save_course.StudentSaveCourseGetSerializer(many=True)})
    def get_save_course(self, request, *args, **kwargs):
        course_ids = StudentSaveCourse.objects.filter(student=self.request.student).values_list("course_id", flat=True)
        queryset = Course.objects.filter(id__in=course_ids)
        filter_queryset = queryset
        page_queryset = self.paginate_queryset(filter_queryset, request)
        serializer = student_save_course.StudentSaveCourseGetSerializer(page_queryset, many=True,
                                                                        context={"request": self.request})
        data = self.get_paginated_response(serializer.data).data
        return SuccessGetResponse.response(data)
