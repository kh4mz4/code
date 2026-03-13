from django.db import models


def lesson_video_path(instance, filename):
    return f"{instance.course.title}/lesson/{instance.name}/{filename}"


class Lesson(models.Model):
    course = models.ForeignKey("courses.Course", on_delete=models.CASCADE)
    name = models.CharField(max_length=125)
    video = models.TextField(default="")
    file = models.FileField(default=None, null=True, blank=True)
    index = models.IntegerField(default=1)

    class Meta:
        db_table = "lesson"
        ordering = ["-id"]


class StudentLesson(models.Model):
    client = models.ForeignKey("students.Students", on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "client_open_lesson"
        ordering = ['-id']
