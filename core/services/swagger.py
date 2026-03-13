from drf_yasg import openapi, views
from django.urls import path, include
from drf_yasg.views import get_schema_view
from rest_framework.permissions import AllowAny
from drf_yasg.inspectors import SwaggerAutoSchema


schema_view_admin = get_schema_view(
    openapi.Info(
        title="DOCERE",
        default_version="v1.0.0",
        description="This core functionalities of all ZK projects",
        contact=openapi.Contact(email="sulmaneyev@gmail.com")
    ),
    permission_classes=[AllowAny],
    patterns=[path("api/v1/admin/", include("v1.root.admin"))],
)

schema_view_students = get_schema_view(
    openapi.Info(
        title="DOCERE",
        default_version="v1.0.0",
        description="This core functionalities of all ZK projects",
        contact=openapi.Contact(email="sulmaneyev@gmail.com")
    ),
    permission_classes=[AllowAny],
    patterns=[path("api/v1/students/", include("v1.root.student"))],
)

schema_view_payme = get_schema_view(
    openapi.Info(
        title="DOCERE",
        default_version="v1.0.0",
        description="This core functionalities of all ZK projects",
        contact=openapi.Contact(email="sulmaneyev@gmail.com")
    ),
    permission_classes=[AllowAny],
    patterns=[path("api/v1/payme/", include("v1.transactions.root.payment.payme"))],
)

schema_view_click = get_schema_view(
    openapi.Info(
        title="DOCERE",
        default_version="v1.0.0",
        description="This core functionalities of all ZK projects",
        contact=openapi.Contact(email="sulmaneyev@gmail.com")
    ),
    permission_classes=[AllowAny],
    patterns=[path("api/v1/click/", include("v1.transactions.root.payment.click"))],
)

schema_view_uzum = get_schema_view(
    openapi.Info(
        title="DOCERE",
        default_version="v1.0.0",
        description="This core functionalities of all ZK projects",
        contact=openapi.Contact(email="sulmaneyev@gmail.com")
    ),
    permission_classes=[AllowAny],
    patterns=[path("api/v1/uzum/", include("v1.transactions.root.payment.uzum"))],
)

schema_view_visa = get_schema_view(
    openapi.Info(
        title="DOCERE",
        default_version="v1.0.0",
        description="This core functionalities of all ZK projects",
        contact=openapi.Contact(email="sulmaneyev@gmail.com")
    ),
    permission_classes=[AllowAny],
    patterns=[path("api/v1/visa/", include("v1.transactions.root.payment.visa"))],
)
