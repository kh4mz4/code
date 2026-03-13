from django.urls import path, include


urlpatterns = [
    path("auth/", include(('v1.admins.root.auth', "staffs"), "auth_staff"),),
    path("admins/", include(('v1.admins.root.admin', "staffs"), "admins"),),
    path("category/", include(('v1.directory.root.admin.category', "directory"), "category"),),
    path("tegs/", include(('v1.directory.root.admin.teg', "directory"), "tags"),),
    path("course/", include(('v1.directory.root.admin.courses', "courses"), "admin_course"),),
    path("transactions/", include(('v1.transactions.root.admin.transaction', "transactions"), "transaction"),),
]
