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
