from rest_framework.viewsets import ViewSet
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import AllowAny

from core.utils import response
from directory.models import Teg
from shared.rest_framework.paging import BasePagination
from v1.directory.serializers import tegs as teg_serializers
from core.services.base import BaseAdminViewSet


class AdminTegViewSet(BaseAdminViewSet):

    @swagger_auto_schema(request_body=teg_serializers.TegCreateUpdateSerializer)
    def create_teg(self, request, *args, **kwargs):
        serializer = teg_serializers.TegCreateUpdateSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return response.SuccessCreatedResponse.response(serializer.data)

    @swagger_auto_schema(request_body=teg_serializers.TegCreateUpdateSerializer)
    def update_teg(self, request, *args, **kwargs):
        if teg_uuid := kwargs.get("teg"):
            try:
                teg_obj = Teg.objects.get(uuid=teg_uuid)
                serializer = teg_serializers.TegCreateUpdateSerializer(data=request.data, many=True, instance=teg_obj)
                if serializer.is_valid(raise_exception=True):
                    serializer.save()
                    return response.SuccessUpdateResponse.response(serializer.data)
            except Teg.DoesNotExist:
                return response.TegDoesNotExistResponse.response()
        else:
            return response.TegUUIDWasNotProvidedResponse.response()

    def del_teg(self, request, *args, **kwargs):
        if teg_uuid := kwargs.get("teg"):
            try:
                teg_obj = Teg.objects.get(uuid=teg_uuid)
                teg_obj.delete()
                return response.SuccessDeleteResponse.response()
            except Teg.DoesNotExist:
                return response.TegDoesNotExistResponse.response()
        else:
            return response.TegUUIDWasNotProvidedResponse.response()


class GetTegViewSet(ViewSet, BasePagination):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(responses={200: teg_serializers.TegGetSerializer(many=True)})
    def get_teg(self, request, *args, **kwargs):
        teg = Teg.objects.all()
        filter_teg = teg
        page_objects = self.paginate_queryset(filter_teg, request)
        serializer_data = teg_serializers.TegGetSerializer(page_objects, many=True,
                                                           context={"request": self.request}).data
        data = self.get_paginated_response(serializer_data).data
        return response.SuccessGetResponse.response(data)

    @swagger_auto_schema(responses={200: teg_serializers.TegGetSerializer(many=False)})
    def get_teg_for_uuid(self, request, *args, **kwargs):
        if teg_uuid := kwargs.get("teg"):
            try:
                teg_obj = Teg.objects.get(uuid=teg_uuid)
                data = teg_serializers.TegGetSerializer(teg_obj, many=False, context={"request": self.request}).data
                return response.SuccessGetResponse.response(data)
            except Teg.DoesNotExist:
                return response.TegDoesNotExistResponse.response()
        else:
            return response.TegUUIDWasNotProvidedResponse.response()
