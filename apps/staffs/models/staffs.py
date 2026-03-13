import uuid6
from django.db import models
from django.contrib.auth.models import AbstractBaseUser


def path_upload_to(instance, filename):
    return f"staff/{instance.id}/{filename}"


class JobType(models.Model):
    name = models.JSONField()
    is_active = models.BooleanField(default=False)


class Staff(AbstractBaseUser):
    uuid = models.UUIDField(unique=True, default=uuid6.uuid7)
    email = models.EmailField(unique=True, blank=True, null=True)
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True)
    role = models.ForeignKey("staffs.Role", on_delete=models.PROTECT)
    income_percent = models.DecimalField(max_digits=3, decimal_places=2, blank=True, default=0)
    avatar = models.ImageField(null=True, blank=True, default=None, upload_to=path_upload_to)
    balance = models.DecimalField(max_digits=10, decimal_places=3, default=0)

    description = models.TextField(null=True, blank=True, default=None)

    first_name = models.CharField(max_length=125)
    last_name = models.CharField(max_length=125)
    mid_name = models.CharField(max_length=125)

    job_type = models.ForeignKey(JobType, on_delete=models.SET_NULL, default=None, null=True)

    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = "staffs"
        ordering = ["-id"]

    def get_full_name(self):
        return f"{self.first_name} {self.last_name} {self.mid_name}"

    def get_job_type(self):
        try:
            if job_type := self.job_type:
                return job_type.name
            else:
                return None
        except Exception as e:
            print(e)
            return None
