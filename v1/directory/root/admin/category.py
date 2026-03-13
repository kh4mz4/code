from django.urls import path

from v1.directory.views.category import AdminCategoryViewSet, CategoryGetViewSet


urlpatterns = [
    path("create_category/", AdminCategoryViewSet.as_view({"post": "create_category"}), name="create_category"),
    path("update_category/<uuid:category>/", AdminCategoryViewSet.as_view({"patch": "update_category"}),
         name="update_category"),
    path("del_category/<uuid:category>/", AdminCategoryViewSet.as_view({"delete": "del_category"}),
         name="del_category"),

    path("get_category/", CategoryGetViewSet.as_view({"get": "get_category"}), name="get_category"),
    path("get_category_for_uuid/<uuid:category>/", CategoryGetViewSet.as_view({"get": "get_category_for_uuid"}),
         name="get_category_for_uuid"),
]
