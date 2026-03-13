from django.urls import path

from v1.directory.views.tegs import AdminTegViewSet, GetTegViewSet

urlpatterns = [
    path("create_teg/", AdminTegViewSet.as_view({"post": "create_teg"}), name="create_teg"),
    path("update_teg/<uuid:teg>/", AdminTegViewSet.as_view({"patch": "update_teg"}), name="update_teg"),
    path("del_teg/<uuid:teg>/", AdminTegViewSet.as_view({"delete": "del_teg"}), name="del_teg"),
    path("get_teg/", GetTegViewSet.as_view({"get": "get_teg"}), name="get_teg"),
    path("get_teg_for_uuid/<uuid:teg>/", GetTegViewSet.as_view({"get": "get_teg_for_uuid"}), name="get_teg_for_uuid"),
]
