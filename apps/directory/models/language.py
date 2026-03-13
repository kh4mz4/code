from django.db import models


class Language(models.TextChoices):
    UZ = "UZ"
    RU = "RU"
    EN = "EN"
