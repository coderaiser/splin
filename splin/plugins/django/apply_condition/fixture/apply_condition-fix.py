from django.db import models

a = models.CheckConstraint(condition=models.Q(age__gte=18), name='a')
