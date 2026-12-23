# pandas

## apply-read-csv

`read_table` is `read_csv` with a tab as the separator.

See [Ruff, PD012](https://docs.astral.sh/ruff/rules/pandas-use-of-dot-read-table/).

### ❌ Incorrect

```py
import pandas as pd

pd.read_table(f)
```

### ✅ Correct

```py
import pandas as pd

pd.read_csv(f, sep='\t')
```

## apply-offset-aliases

The aliases `'M'`, `'Q'` and `'Y'` are deprecated in pandas 2.2 and removed in pandas 3.0.

See [pandas 2.2 release notes](https://pandas.pydata.org/docs/whatsnew/v2.2.0.html#deprecate-aliases-m-q-y-etc-in-favour-of-me-qe-ye-etc-for-offsets) and [pandas 3.0 release notes](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html).

### ❌ Incorrect

```py
import pandas as pd

pd.date_range(a, periods=3, freq='M')
```

### ✅ Correct

```py
import pandas as pd

pd.date_range(a, periods=3, freq='ME')
```
