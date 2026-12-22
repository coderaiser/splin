from django.db.models import StringAgg
from django.contrib.postgres.aggregates import ArrayAgg

StringAgg('name', ', ')
