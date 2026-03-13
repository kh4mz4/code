from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework.viewsets import ViewSet
from rest_framework.permissions import AllowAny

from core.utils import response
from courses.models import Course
from shared.rest_framework.paging import BasePagination
from staffs.models import Staff
from v1.teachers.serializers import teacher_info as teacher_info_serializer


class GetTeacherInfoView(ViewSet, BasePagination):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(responses={200: teacher_info_serializer.TeacherInfoSerializer(many=False)})
    def get_teacher_course_detail(self, request, *args, **kwargs):
        if teacher_uuid := kwargs.get("teacher_uuid"):
            try:
                staff = Staff.objects.get(uuid=teacher_uuid)
            except Staff.DoesNotExist:
                return response.TeacherDoesNotExistResponse.response()
            else:
                serializer = teacher_info_serializer.TeacherInfoSerializer(staff, many=False,
                                                                           context={"request": self.request})
                return response.SuccessGetResponse.response(serializer.data)
        else:
            return response.CourseUUIDDoesNotGiven.response()

    @swagger_auto_schema(responses={200: teacher_info_serializer.TeacherCourseSerializer(many=True)},
                         manual_parameters=[
                             openapi.Parameter("page", openapi.IN_QUERY, description="page", type=openapi.TYPE_NUMBER),
                             openapi.Parameter("page_size", openapi.IN_QUERY, description="page_size",
                                               type=openapi.TYPE_NUMBER),

                         ])
    def get_teacher_course(self, request, *args, **kwargs):
        if teacher_uuid := kwargs.get("teacher_uuid"):
            course = Course.objects.filter(teacher__uuid=teacher_uuid)
            page_course = self.paginate_queryset(course, request)
            serializer = teacher_info_serializer.TeacherCourseSerializer(page_course, many=True,
                                                                         context={"request": self.request})
            data = self.get_paginated_response(serializer.data).data
            return response.SuccessGetResponse.response(data)
        else:
            return response.TeacherUUIDDoesNotGiven.response()
