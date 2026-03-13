from django.db import models


class PromoCode(models.Model):
    name = models.CharField(max_length=125, unique=True)
    price_discount = models.DecimalField(max_digits=16, decimal_places=2, default=None, null=True)
    price_percent = models.DecimalField(max_digits=4, decimal_places=2, default=None, null=True)
    description = models.TextField(default="")

    class Meta:
        db_table = "promo_code"
