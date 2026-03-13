from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.directory.views import tegs


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    # register and check for email
    path("get_teg/", tegs.GetTegViewSet.as_view({"get": "get_teg"}),
         name="get_teg"),

]
