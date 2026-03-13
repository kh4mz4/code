from django.urls import path, include
from rest_framework.routers import DefaultRouter

from v1.directory.views import category


router = DefaultRouter()

urlpatterns = [
    path("", include(router.urls)),
    # register and check for email
    path("get_category/", category.CategoryGetViewSet.as_view({"get": "get_category"}),
         name="get_category"),

]
