from django.db import models


class Faq(models.Model):
    title = models.CharField(max_length=225)
    description = models.TextField()

    class Meta:
        db_table = "faq"
        ordering = ['-id']
