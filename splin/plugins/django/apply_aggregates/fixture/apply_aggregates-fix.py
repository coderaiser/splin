from django.contrib.postgres.aggregates import ArrayAgg
from django.db.models import BitAnd, StringAgg, Value

a = StringAgg('name', delimiter=Value(', '))
b = StringAgg('name', Value(';'))
c = BitAnd('flags')
