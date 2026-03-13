from uuid6 import uuid7
from django.db import models
from django.contrib.auth.models import AbstractUser

from directory.models import Language


class Students(AbstractUser):
    uuid = models.UUIDField(unique=True, default=uuid7)
    email = models.EmailField(unique=True, blank=True, null=True, default=None)
    username = models.CharField(max_length=50, unique=True, blank=True, null=True, default=None)
    phone_number = models.CharField(max_length=20, unique=True, blank=True, null=True, default=None)

    google_access_token = models.CharField(max_length=100, null=True, blank=True, default=None)

    avatar = models.ImageField(default=None, blank=True, null=True)
    coin = models.DecimalField(max_digits=12, decimal_places=12)
    language = models.CharField(max_length=2, choices=Language.choices, default=Language.RU)
    full_name = models.CharField(max_length=255, default="")

    created_date = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    groups = None
    user_permissions = None

    class Meta:
        db_table = "students"
        ordering = ['-id']


class StudentSaveCourse(models.Model):
    student = models.ForeignKey(Students, on_delete=models.CASCADE)
    course = models.ForeignKey("courses.Course", on_delete=models.CASCADE)
    save_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "student_save_course"
        ordering = ['-id']
