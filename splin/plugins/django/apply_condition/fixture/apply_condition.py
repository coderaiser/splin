from django.db import models

a = models.CheckConstraint(check=models.Q(age__gte=18), name='a')
