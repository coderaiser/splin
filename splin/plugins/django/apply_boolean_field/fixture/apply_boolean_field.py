from django.db import models
from django.db.models import Model, NullBooleanField


class A(Model):
    a = models.NullBooleanField()
    b = NullBooleanField('B')
