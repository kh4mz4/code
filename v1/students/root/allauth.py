from django.urls import path
from v1.students.views import auth

urlpatterns = [
    path("google/", auth.GoogleAuthView.as_view({"post": "post_google"}), name="google"),
]
