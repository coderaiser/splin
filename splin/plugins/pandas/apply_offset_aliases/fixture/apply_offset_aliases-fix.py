import pandas as pd
from pandas import date_range

pd.date_range(a, periods=3, freq='ME')
date_range(a, b, freq='2QE-NOV')
pd.date_range(a, b, freq='YE')
pd.date_range(a, b, freq="BME")
