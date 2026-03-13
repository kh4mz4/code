from rest_framework.viewsets import ViewSet
from rest_framework.response import Response

from core.services import permission


class BaseApiResponse:
    status_code: int = None
    success: bool = True
    msg: dict = None

    @classmethod
    def response(cls, data=None, error=None):

        return Response(
            {
                "success": cls.success,
                "msg": cls.msg,
                "error": error,
                "data": data,
            },
            status=cls.status_code
        )


class BaseAdminViewSet(ViewSet):
    permission_classes = (permission.IsAdminAuthenticated, )


class BaseTeacherViewSet(ViewSet):
    permission_classes = (permission.IsTeacherAuthenticated, )


class BaseStudentViewSet(ViewSet):
    permission_classes = [permission.IsStudentAuthenticated]
