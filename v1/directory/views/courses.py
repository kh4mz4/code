from django.db.models import Q
from drf_yasg import openapi
from rest_framework.viewsets import ViewSet
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import AllowAny

from core.utils import response
from core.services.base import BaseAdminViewSet
from shared.rest_framework.paging import BasePagination
from v1.directory.serializers import courses as course_serializer
from v1.directory.serializers import course_detail as course_detail_serializer
from courses.models import Course, CourseCategory, CourseTeg, LearningOutcome, Lesson, Comment


class AdminCourseViewSet(BaseAdminViewSet):

    @swagger_auto_schema(request_body=course_serializer.CourseCreateUpdateSerializer)
    def create_course(self, request, *args, **kwargs):
        serializer = course_serializer.CourseCreateUpdateSerializer(data=request.data,
                                                                    context={"request": self.request})
        if serializer.is_valid(raise_exception=True):

            serializer.save()
            return response.SuccessCreatedResponse.response(serializer.data)

    @swagger_auto_schema(request_body=course_serializer.CourseCreateUpdateSerializer)
    def update_course(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course"):
            try:
                course = Course.objects.get(unique_uuid=course_uuid)
            except Course.DoesNotExist:
                return response
            else:
                serializer = course_serializer.CourseCreateUpdateSerializer(data=request.data, instance=course,
                                                                            context={"request": self.request}
                                                                            )
                if serializer.is_valid(raise_exception=True):
                    serializer.save()
                    return response.SuccessUpdateResponse.response(serializer.data)
        else:
            return response.CourseUUIDDoesNotGiven.response()


class CourseGetViewSet(ViewSet, BasePagination):
    permission_classes = (AllowAny, )

    def filter_course(self, courses):
        if categories := self.request.query_params.getlist("category"):
            course_ids = CourseCategory.objects.filter(category__unique_uuid__in=categories
                                                       ).values_list("course_id", flat=True)
            courses = courses.filter(id__in=course_ids)
        if tags := self.request.query_params.getlist("tag"):
            course_ids = CourseTeg.objects.filter(teg__uuid__in=tags).values_list("course_id", flat=True)
            courses = courses.filter(id__in=course_ids)
        if teacher_id := self.request.query_params.get("teacher"):
            courses = courses.filter(teacher_id=teacher_id)
        if search := self.request.query_params.get("search"):
            courses = courses.filter(
                Q(title__icontains=search) | Q(description__icontains=search) | Q(discount_percent__icontains=search)
            )
        if lang := self.request.query_params.getlist("language[]"):
            courses = courses.filter(language__in=lang)
        if stars := self.request.query_params.get("stars"):
            courses = courses.filter(stars__gte=stars)
        if price_start := self.request.query_params.get("price_start"):
            courses = courses.filter(price_sum__gte=price_start)
        if price_end := self.request.query_params.get("price_end"):
            courses = courses.filter(price_sum__lte=price_end)

        return courses

    @swagger_auto_schema(
        responses={200: course_serializer.CourseGetSerializer(many=True)},
        manual_parameters=[
            openapi.Parameter("category", openapi.IN_QUERY, description="category", type=openapi.TYPE_STRING),
            openapi.Parameter("tag", openapi.IN_QUERY, description="tag", type=openapi.TYPE_STRING),
            openapi.Parameter("search", openapi.IN_QUERY, description="search", type=openapi.TYPE_STRING),
            openapi.Parameter("teacher", openapi.IN_QUERY, description="teacher", type=openapi.TYPE_NUMBER),

            openapi.Parameter("language", openapi.IN_QUERY, description="language", type=openapi.TYPE_STRING),
            openapi.Parameter("stars", openapi.IN_QUERY, description="stars", type=openapi.TYPE_NUMBER),
            openapi.Parameter("price_start", openapi.IN_QUERY, description="price_start", type=openapi.TYPE_NUMBER),
            openapi.Parameter("price_end", openapi.IN_QUERY, description="price_end", type=openapi.TYPE_NUMBER),

            openapi.Parameter("page", openapi.IN_QUERY, description="page", type=openapi.TYPE_NUMBER),
            openapi.Parameter("page_size", openapi.IN_QUERY, description="page_size", type=openapi.TYPE_NUMBER),
        ])
    def get_course(self, request, *args, **kwargs):
        courses = Course.objects.all()
        course_filter_objs = self.filter_course(courses)
        course_page_objs = self.paginate_queryset(course_filter_objs, request)
        serializer_data = course_serializer.CourseGetSerializer(course_page_objs,
                                                                many=True, context={"request": self.request}).data
        data = self.get_paginated_response(serializer_data).data
        return response.SuccessGetResponse.response(data)


class CourseDetailViewSet(ViewSet, BasePagination):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(responses={200: course_detail_serializer.CourseDetailSerializer(many=False)})
    def get_course_detail(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            try:
                course = Course.objects.get(unique_uuid=course_uuid)
            except Course.DoesNotExist:
                return
            else:
                serializer = course_detail_serializer.CourseDetailSerializer(
                    course, many=False, context={"request": self.request})
                data = serializer.data
                return response.SuccessGetResponse.response(data)
        else:
            return

    @swagger_auto_schema(responses={200: course_detail_serializer.LearningOutcomeCourseDetailSerializer(many=True)})
    def get_learning_outcome(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            try:
                learning_outcome = LearningOutcome.objects.filter(course__unique_uuid=course_uuid)
            except Course.DoesNotExist:
                return
            else:
                serializer = course_detail_serializer.LearningOutcomeCourseDetailSerializer(
                    learning_outcome, many=True, context={"request": self.request})
                data = {"learning_outcomes_data": serializer.data, "count": learning_outcome.count()}
                return response.SuccessGetResponse.response(data)
        else:
            return

    @swagger_auto_schema(responses={200: course_detail_serializer.CourseDetailLessonSerializer(many=True)})
    def get_lesson(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            try:
                lessons = Lesson.objects.filter(course__unique_uuid=course_uuid)
            except Exception as e:
                print(e)
                return
            else:
                page_queryset = self.paginate_queryset(lessons, request)
                serializer = course_detail_serializer.CourseDetailLessonSerializer(
                    page_queryset, many=True, context={"request": self.request})
                data = self.get_paginated_response(serializer.data).data
                return response.SuccessGetResponse.response(data)
        else:
            return

    @swagger_auto_schema(responses={200: course_detail_serializer.CourseDetailCommentSerializer(many=True)})
    def get_comments(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            try:
                comments = Comment.objects.filter(course__unique_uuid=course_uuid)
            except Exception as e:
                print(e)
                return
            else:
                page_queryset = self.paginate_queryset(comments, request)
                serializer = course_detail_serializer.CourseDetailCommentSerializer(
                    page_queryset, many=True, context={"request": self.request})
                data = self.get_paginated_response(serializer.data).data
                return response.SuccessGetResponse.response(data)
        else:
            return

    @swagger_auto_schema(responses={200: course_detail_serializer.CourseDetailTeacherSerializer(many=False)})
    def get_teacher_info(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            try:
                course = Course.objects.get(unique_uuid=course_uuid)
            except Course.DoesNotExist:
                return
            else:
                data = course_detail_serializer.CourseDetailTeacherSerializer(
                    course, many=False, context={"request": self.request}).data
                return response.SuccessGetResponse.response(data)
        else:
            return

    @swagger_auto_schema(responses={200: course_detail_serializer.RecommendedCourseSerializer(many=True)})
    def recommended_course(self, request, *args, **kwargs):
        if course_uuid := kwargs.get("course_uuid"):
            course = Course.objects.filter(teacher__courses__unique_uuid=course_uuid).distinct()[:3]
            data = course_detail_serializer.RecommendedCourseSerializer(
                course, many=True, context={"request": self.request}).data
            return response.SuccessGetResponse.response(data)
        else:
            return
