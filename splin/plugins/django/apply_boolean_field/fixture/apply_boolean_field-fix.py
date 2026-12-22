from django.db import models
from django.db.models import Model, BooleanField


class A(Model):
    a = models.BooleanField(null=True)
    b = BooleanField('B', null=True)
