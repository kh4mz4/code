from django.db import models


class Comment(models.Model):
    client = models.ForeignKey("students.Students", on_delete=models.CASCADE)
    content = models.TextField()
    stars = models.DecimalField(max_digits=4, decimal_places=2)
    date = models.DateTimeField(auto_now_add=True)
    course = models.ForeignKey("courses.Course", on_delete=models.CASCADE, related_name="comments")

    class Meta:
        db_table = "comment"
        ordering = ["-id"]

    def save(
        self,
        *args,
        force_insert=False,
        force_update=False,
        using=None,
        update_fields=None,
    ):
        comments = Comment.objects.filter(course_id=self.course_id)
        self.course.stars = comments.aggregate(models.Sum("stars")).get("stars_sum") // comments.count()
        self.course.save()
        return super(Comment, self).save(*args, force_insert, force_update, using, update_fields)
