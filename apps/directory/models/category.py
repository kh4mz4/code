import uuid6
from django.db import models


class Category(models.Model):
    unique_uuid = models.UUIDField(default=uuid6.uuid7, unique=True, blank=True)
    unique_name = models.CharField(max_length=225, unique=True)
    name = models.JSONField()
    category = models.ForeignKey("self", on_delete=models.PROTECT, related_name="parent", null=True, blank=True)
    is_active = models.BooleanField(default=False)
    teg = models.ForeignKey("directory.Teg", default=None, null=True, blank=True, on_delete=models.SET_NULL)

    class Meta:
        db_table = "category"
        ordering = ["-id"]
