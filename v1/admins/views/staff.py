from drf_yasg.utils import swagger_auto_schema

from core.utils import response
from core.services.base import BaseAdminViewSet
from v1.admins.serializers.staff import StaffCreateSerializer


class StaffViewSet(BaseAdminViewSet):

    @swagger_auto_schema(request_body=StaffCreateSerializer)
    def create_staff(self, request, *args, **kwargs):
        serializer = StaffCreateSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return response.SuccessCreatedResponse.response(serializer.data)
