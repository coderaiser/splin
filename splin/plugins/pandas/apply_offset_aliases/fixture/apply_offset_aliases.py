import pandas as pd
from pandas import date_range

pd.date_range(a, periods=3, freq='M')
date_range(a, b, freq='2Q-NOV')
pd.date_range(a, b, freq='Y')
pd.date_range(a, b, freq="BM")
