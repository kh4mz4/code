from django.db import models

from shared.django.queryset import DeleteManager, AllQuerysetManager, DeletedQuerysetManager


class BaseModel(models.Model):
    created_date = models.DateField(auto_now_add=True)
    modified_date = models.DateField(auto_now=True)

    class Meta:
        abstract = True


class DeleteModel(models.Model):
    is_delete = models.BooleanField(default=False)

    objects = DeleteManager()
    all_objects = AllQuerysetManager()
    deleted_objects = DeletedQuerysetManager()

    class Meta:
        abstract = True

    def delete(self, **kwargs):
        self.is_delete = True
        self.save()
