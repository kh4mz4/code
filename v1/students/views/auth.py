from rest_framework.viewsets import ViewSet
from drf_yasg.utils import swagger_auto_schema
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken

from core.utils import response
from students.models import Students
from v1.students.serializers import auth


class StudentAuthView(ViewSet):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=auth.StudentLoginSerializer,
                         responses={200: auth.StudentLoginDataSerializer(many=False)})
    def student_login(self, request, *args, **kwargs):
        serializer = auth.StudentLoginSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            login = serializer.validated_data.get("login")
            password = serializer.validated_data.get("password")
            try:
                if str(login).isdigit():
                    student = Students.objects.get(phone_number=login)
                else:
                    student = Students.objects.get(email=login)
            except Students.DoesNotExist:
                if str(login).isdigit():
                    return response.StudentPhoneNumberDoesNotExistResponse.response()
                else:
                    return response.StudentEmailDoesNotExistResponse.response()
            else:
                if student.check_password(password):
                    data = auth.StudentLoginDataSerializer(student, many=False, context={"request": self.request}).data
                    return response.SuccessGetResponse.response(data)
                else:
                    return response.StudentPasswordIncorrectResponse.response()

    @swagger_auto_schema(request_body=auth.RefreshTokenSerializer)
    def refresh_token(self, request, *args, **kwargs):
        serializer = auth.RefreshTokenSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            refresh_token = serializer.validated_data.get("refresh_token")
            try:
                refresh = RefreshToken(refresh_token)
                access_token = refresh.access_token
                access_token['student_id'] = refresh.get("student_id")
                access_token = str(access_token)
                data = {
                    "access_token": access_token
                }
                return response.SuccessGetResponse.response(data)
            except Exception as e:
                print(e)
                return response.ErrorResponse.response(error=str(e))


class GoogleAuthView(ViewSet):
    permission_classes = (AllowAny, )

    @swagger_auto_schema(request_body=auth.GoogleSerializer)
    def post_google(self, request, *args, **kwargs):
        return response.SuccessGetResponse.response({})
