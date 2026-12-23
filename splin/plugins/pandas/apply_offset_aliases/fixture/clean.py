import pandas as pd

pd.date_range(a, b, freq='ME')
pd.date_range(a, b, freq='D')
pd.date_range(a, b, freq=freq)
pd.date_range(a, b)
pd.period_range(a, b, freq='M')


class A(B, freq='M'):
    pass
