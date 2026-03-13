from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
import debug_toolbar

from core.services import swagger
from core.settings import DEBUG


urlpatterns = [
    # path("", include("django_prometheus.urls")),
    path("api/v1/__debug__/", include(debug_toolbar.urls)),
    path("api/v1/admin/", include("v1.root.admin")),
    path("api/v1/students/", include("v1.root.student")),
    path("api/v1/payme/", include("v1.transactions.root.payment.payme")),
    path("api/v1/click/", include("v1.transactions.root.payment.click")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if DEBUG:
    dev_routes = [
        path('admin/', admin.site.urls),
        path("api/v1/admin/docs/", swagger.schema_view_admin.with_ui("swagger", cache_timeout=0), name="schema-swagger-web-ui"),
        path("api/v1/students/docs/", swagger.schema_view_students.with_ui("swagger", cache_timeout=0), name="schema-swagger-web-ui"),
        path("api/v1/payme/docs/", swagger.schema_view_payme.with_ui("swagger", cache_timeout=0), name="schema-swagger-web-ui"),
        path("api/v1/click/docs/", swagger.schema_view_click.with_ui("swagger", cache_timeout=0), name="schema-swagger-web-ui"),
    ]

    urlpatterns += dev_routes
