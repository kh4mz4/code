from django.db import models


class Currency(models.Model):
    unique_name = models.CharField(max_length=10, unique=True)
    name = models.JSONField()
    code = models.CharField(max_length=5, unique=True)
    icon = models.CharField(max_length=12)

    class Meta:
        db_table = "currency"
        ordering = ["-id"]
