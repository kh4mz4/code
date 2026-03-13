from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType


class Logs(models.Model):
    date = models.DateTimeField(auto_now_add=True)
    request = models.JSONField(null=True, default=True, blank=True)
    api = models.CharField(max_length=255)

    object_id = models.PositiveIntegerField()

    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    content_object = GenericForeignKey("content_type", "object_id", )

    class Meta:
        db_table = "logs"
        ordering = ["-date"]
