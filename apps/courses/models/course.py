import uuid6
from django.db import models

from directory.models import Language


def course_cover_path(instance, filename):
    return f"{instance.title}/covers/{instance.title}/{filename}"


class Course(models.Model):
    unique_uuid = models.UUIDField(unique=True, default=uuid6.uuid7)
    title = models.CharField(max_length=255)
    cover = models.ImageField(upload_to=course_cover_path, default=None, null=True)
    description = models.TextField()
    teaser = models.FileField()
    teacher = models.ForeignKey("staffs.Staff", on_delete=models.PROTECT, related_name="courses")
    discount_percent = models.DecimalField(max_digits=2, decimal_places=2, default=None, null=True, blank=True)

    price_usd = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price_sum = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    language = models.CharField(max_length=2, choices=Language.choices, default=Language.RU)
    stars = models.IntegerField(default=0)
    time = models.TimeField(default=None, null=True)
    update_date = models.DateTimeField(default=None, null=True)
    is_certificate = models.BooleanField(default=True)

    class Meta:
        db_table = "course"
        ordering = ['-id']

    def get_teacher_full_name(self):
        return self.teacher.get_full_name()


class CourseCategory(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="course_categories")
    category = models.ForeignKey("directory.Category", on_delete=models.PROTECT, related_name="course_categories")

    class Meta:
        db_table = "course_category"


class CourseTeg(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teg = models.ForeignKey("directory.Teg", on_delete=models.CASCADE)

    class Meta:
        db_table = "course_teg"


class CoursePrice(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    currency = models.ForeignKey("directory.Currency", on_delete=models.PROTECT)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    discount = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'course_price'
        ordering = ["-id"]


class LearningOutcome(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    description = models.JSONField()
    index = models.IntegerField(default=0)

    class Meta:
        db_table = "learning_outcome"
        ordering = ["-id"]
