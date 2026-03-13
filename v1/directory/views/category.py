from rest_framework.viewsets import ViewSet
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import AllowAny

from core.utils import response
from courses.models import Course, CourseCategory
from directory.models import Category
from shared.rest_framework.paging import BasePagination
from v1.directory.serializers import category
from core.services.base import BaseAdminViewSet
from v1.directory.filters import category as category_filters


class AdminCategoryViewSet(BaseAdminViewSet):

    @swagger_auto_schema(request_body=category.CategoryCreateUpdateSerializer)
    def create_category(self, request, *args, **kwargs):
        serializer = category.CategoryCreateUpdateSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return response.SuccessCreatedResponse.response(serializer.data)

    @swagger_auto_schema(request_body=category.CategoryCreateUpdateSerializer)
    def update_category(self, request, *args, **kwargs):
        if category_uuid := kwargs.get("category"):
            try:
                category_obj = Category.objects.get(unique_uuid=category_uuid)
                serializer = category.CategoryCreateUpdateSerializer(data=request.data, instance=category_obj)
                if serializer.is_valid(raise_exception=True):
                    serializer.save()
                    return response.SuccessUpdateResponse.response(serializer.data)
            except Category.DoesNotExist:
                return response.CategoryDoesNotExistResponse.response()
        else:
            return response.CategoryUUIDWasNotProvidedResponse.response()

    def del_category(self, request, *args, **kwargs):
        if category_uuid := kwargs.get("category"):
            try:
                if CourseCategory.objects.filter(category__unique_uuid=category_uuid):
                    return response.CategoryDoesNotDeleteCourseResponse.response()
                if Category.objects.filter(category__unique_uuid=category_uuid):
                    return response.CategoryDoesNotDeleteIsHaveCategoryResponse.response()
                category_obj = Category.objects.get(unique_uuid=category_uuid)
                category_obj.delete()
                return response.SuccessDeleteResponse.response()
            except Category.DoesNotExist:
                return response.CategoryDoesNotExistResponse.response()
        else:
            return response.CategoryUUIDWasNotProvidedResponse.response()


class CategoryGetViewSet(ViewSet, BasePagination):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(responses={200: category.CategoryGetSerializer(many=True)})
    def get_category(self, request, *args, **kwargs):
        categories = Category.objects.all()
        filter_category = category_filters.CategoryFilterSet(self.request.query_params, categories).qs
        page_objects = self.paginate_queryset(filter_category, request)
        serializer_data = category.CategoryGetSerializer(page_objects, many=True, context={"request": self.request}).data
        data = self.get_paginated_response(serializer_data).data
        return response.SuccessGetResponse.response(data)

    @swagger_auto_schema(responses={200: category.CategoryGetSerializer(many=False)})
    def get_category_for_uuid(self, request, *args, **kwargs):
        if category_uuid := kwargs.get("category"):
            try:
                category_obj = Category.objects.get(unique_uuid=category_uuid)
                data = category.CategoryGetSerializer(category_obj, many=False, context={"request": self.request}).data
                return response.SuccessGetResponse.response(data)
            except Category.DoesNotExist:
                return response.CategoryDoesNotExistResponse.response()
        else:
            return response.CategoryUUIDWasNotProvidedResponse.response()
