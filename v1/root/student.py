from django.urls import path, include


urlpatterns = [
    path("allauth/", include(('v1.students.root.allauth', "students"), "allauth"),),
    path("register/", include(('v1.students.root.register', "students"), "register"),),
    path("courses/", include(('v1.directory.root.students.course', "courses"), "student_courses"),),
    path("category/", include(('v1.directory.root.students.category', "directory"), "student_category"),),
    path("teg/", include(('v1.directory.root.students.teg', "directory"), "teg"),),
    path("auth/", include(('v1.students.root.auth', "students"), "auth"),),
    path("student_save_course/", include(('v1.students.root.student_save_course', "students"), "student_save_course"),),
    path("transaction/", include(('v1.transactions.root.students.transactions', "transactions"), "student_payment"),),
    path("teachers/", include(('v1.teachers.root.student.teacher_info', "staffs"), "student_teacher"),),
    path("profile/", include(('v1.students.root.profile', "students"), "profile"),),
    path("forgot_password/", include(('v1.students.root.forgot_password', "students"), "forgot_password"),),
]
