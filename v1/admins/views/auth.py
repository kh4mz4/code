from rest_framework.viewsets import ViewSet
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import AllowAny

from core.utils import response
from v1.admins.serializers.auth import AdminAuthSerializer, TeacherAuthSerializer


class StaffAuthView(ViewSet):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=AdminAuthSerializer)
    def admin_login(self, request, *args, **kwargs):
        serializer = AdminAuthSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.validated_data
            return response.LoginSuccessResponse.response(data)


class TeacherAuthViewSet(ViewSet):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=TeacherAuthSerializer)
    def teacher_login(self, request, *args, **kwargs):
        serializer = TeacherAuthSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            data = serializer.validated_data
            return response.LoginSuccessResponse.response(data)
