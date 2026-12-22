from django.contrib.postgres.aggregates import ArrayAgg, BitAnd, StringAgg

a = StringAgg('name', delimiter=', ')
b = StringAgg('name', ';')
c = BitAnd('flags')
