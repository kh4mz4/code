from django.db import models


class Module(models.Model):
    unique_name = models.CharField(unique=True, max_length=125)
    title = models.CharField(max_length=225)
    parent = models.ForeignKey("self", on_delete=models.CASCADE)

    class Meta:
        db_table = "module"
        ordering = ['-id']


class Permission(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE)
    role = models.ForeignKey("staffs.Role", on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    draft = models.BooleanField(default=True)
    url = models.TextField(null=True, default=None)
    method = models.TextField(null=True, default=None)

    class Meta:
        db_table = "permission"
        ordering = ["-id"]
