from uuid6 import uuid7
from django.db import models


class Teg(models.Model):
    uuid = models.UUIDField(unique=True, default=uuid7)
    name = models.JSONField()

    class Meta:
        db_table = "teg"
        ordering = ['-id']
