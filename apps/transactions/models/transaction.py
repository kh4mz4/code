import uuid6
from django.db import models
from datetime import timedelta
from django.utils import timezone


def default_timeout():
    return timezone.now() + timedelta(hours=1)


class TransactionType(models.TextChoices):
    CASH = "CASH"
    UZUM = "UZUM"
    PAYNET = "PAYNET"
    PAYME = "PAYME"
    CLICK = "CLICK"
    VISA = "VISA"


class TransactionStatus(models.TextChoices):
    WAITING = "WAITING"
    SUCCESS = "SUCCESS"
    REJECTED = "REJECTED"
    CONFIRMED = "CONFIRMED"


class PriceType(models.TextChoices):
    USD = "USD"
    UZS = "UZS"


class Transaction(models.Model):
    transaction_uuid = models.UUIDField(unique=True, default=uuid6.uuid7, blank=True)

    student = models.ForeignKey("students.Students", on_delete=models.PROTECT)
    course = models.ForeignKey("courses.Course", on_delete=models.PROTECT)

    payment_id = models.CharField(max_length=256, null=True)
    payment_price = models.CharField(default="0", max_length=12)
    price_type = models.CharField(max_length=3, choices=PriceType.choices, default=PriceType.USD)
    payment_price_discount = models.CharField(default="0", max_length=12)
    payment_type = models.CharField(max_length=10, choices=TransactionType.choices, default=TransactionType.CASH)

    create_date = models.DateTimeField(auto_now_add=True)
    generated_url = models.CharField(max_length=512, null=True)

    promo_code = models.ForeignKey("transactions.PromoCode", on_delete=models.SET_NULL, null=True, blank=True)

    status = models.CharField(max_length=10, default=TransactionStatus.WAITING, choices=TransactionStatus.choices)

    state = models.IntegerField(default=1)  # payme 1 -> создана; 2 -> завершена; -1 -> timeout отмена; -2 -> отмена

    check_file = models.FileField(blank=True, null=True, default=None)

    # >> payme fields <<
    reason = models.IntegerField(default=None, null=True)
    perform_time = models.BigIntegerField(default=0)
    cancel_time = models.BigIntegerField(default=0)
    timeout = models.DateTimeField(default=default_timeout, null=True, blank=True)
    create_time_at = models.BigIntegerField(default=0)

    units = models.CharField(max_length=15, unique=True, blank=True, null=True, default=None)
    vat_percent = models.IntegerField(null=True, blank=True, default=0)
    package_code = models.CharField(max_length=6, null=True, default=None)
    code = models.CharField(max_length=15, blank=True, null=True, default=None)
    count = 1

    # >> click fields <<

    class Meta:
        db_table = "transaction"
