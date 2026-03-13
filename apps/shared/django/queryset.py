from django.db import models


class BaseQueryset(models.QuerySet):

    def delete(self):
        self.update(is_delete=True)


class DeleteManager(models.Manager):

    def get_queryset(self):
        return BaseQueryset(self.model).filter(is_delete=False)


class AllQuerysetManager(models.Manager):

    def get_queryset(self):
        return BaseQueryset(self.model).all()


class DeletedQuerysetManager(models.Manager):

    def get_queryset(self):
        return BaseQueryset(self.model).filter(is_delete=True)
