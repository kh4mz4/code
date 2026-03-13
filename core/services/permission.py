from rest_framework.permissions import BasePermission

from core.services.exceptions import StudentTokenHasNotID


class IsStudentAuthenticated(BasePermission):

    def has_permission(self, request, view):
        try:
            if str(request.path) == "/api/v1/students/docs/":
                return True
            if access_token := request.auth:
                if access_token.get("student_key") or access_token.get("student_id"):
                    request.staff = None
                    request.student = request.user
                    return True
                else:
                    raise StudentTokenHasNotID()
            else:
                raise StudentTokenHasNotID()
        except Exception as e:
            print("IsAdminAuthenticated error: ", e)

        raise StudentTokenHasNotID()


class IsAdminAuthenticated(BasePermission):

    def has_permission(self, request, view):
        try:
            if str(request.path) == "/api/v1/admin/docs/":
                return True
            if access_token := request.auth:
                if access_token.get("staff_key") or access_token.get("staff_id"):
                    if user := request.user:
                        if role := user.role:
                            if not role.is_teacher:

                                request.staff = user
                                request.student = None
                                return True
                            else:
                                raise StudentTokenHasNotID()
                        else:
                            raise StudentTokenHasNotID()
                    else:
                        raise StudentTokenHasNotID()
                else:
                    raise StudentTokenHasNotID()
            else:
                raise StudentTokenHasNotID()
        except Exception as e:
            print("IsAdminAuthenticated error: ", e)

        raise StudentTokenHasNotID()


class IsTeacherAuthenticated(BasePermission):

    def has_permission(self, request, view):
        try:
            if str(request.path) == "/api/v1/admin/docs/":
                return True
            if access_token := request.auth:
                if access_token.get("staff_key"):
                    if user := request.user:
                        if role := user.role:
                            if role.is_teacher:

                                request.staff = user
                                request.student = None
                                return True
                            else:
                                raise StudentTokenHasNotID()
                        else:
                            raise StudentTokenHasNotID()
                    else:
                        raise StudentTokenHasNotID()
                else:
                    raise StudentTokenHasNotID()
            else:
                raise StudentTokenHasNotID()
        except Exception as e:
            print("IsAuthIsTeacherAuthenticatedenticated error: ", e)
        raise StudentTokenHasNotID()
