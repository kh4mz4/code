from django.db import models


class Role(models.Model):
    unique_name = models.CharField(max_length=120, unique=True)
    name = models.CharField(max_length=120)
    is_teacher = models.BooleanField(default=False)

    class Meta:
        db_table = "role"
        ordering = ['-id']
