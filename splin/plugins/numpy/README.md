# numpy

## apply-trapezoid

`np.trapz` is removed in NumPy 2.4.

> `trapz`: Use `np.trapezoid` or a `scipy.integrate` function instead.
>
> (c) [NumPy 2.0 migration guide](https://numpy.org/devdocs/numpy_2_0_migration_guide.html#main-namespace)

### ❌ Incorrect

```py
import numpy as np

np.trapz(y, x)
```

### ✅ Correct

```py
import numpy as np

np.trapezoid(y, x)
```

## apply-vstack

`np.row_stack` is removed in NumPy 2.5.

> `row_stack`: Use `np.vstack` instead (`row_stack` was an alias for `vstack`).
>
> (c) [NumPy 2.0 migration guide](https://numpy.org/devdocs/numpy_2_0_migration_guide.html#main-namespace)

### ❌ Incorrect

```py
import numpy as np

np.row_stack((a, b))
```

### ✅ Correct

```py
import numpy as np

np.vstack((a, b))
```

## apply-reductions

`np.product`, `np.cumproduct`, `np.alltrue` and `np.sometrue` are removed in NumPy 2.0.

> `alltrue`: Use `np.all` instead.
> `cumproduct`: Use `np.cumprod` instead.
> `product`: Use `np.prod` instead.
> `sometrue`: Use `np.any` instead.
>
> (c) [NumPy 2.0 migration guide](https://numpy.org/devdocs/numpy_2_0_migration_guide.html#main-namespace)

### ❌ Incorrect

```py
import numpy as np

np.product(a)
np.sometrue(a)
```

### ✅ Correct

```py
import numpy as np

np.prod(a)
np.any(a)
```

## apply-constants

`np.NaN` and `np.Inf` are removed in NumPy 2.0.

> `Inf`: Use `np.inf` instead.
> `NaN`: Use `np.nan` instead.
>
> (c) [NumPy 2.0 migration guide](https://numpy.org/devdocs/numpy_2_0_migration_guide.html#main-namespace)

### ❌ Incorrect

```py
import numpy as np

a = np.NaN
b = np.Inf
```

### ✅ Correct

```py
import numpy as np

a = np.nan
b = np.inf
```

## apply-builtin-types

`np.int`, `np.float`, `np.complex`, `np.object` and `np.str` are removed since NumPy 1.24.

> The deprecation for the aliases `np.object`, `np.bool`, `np.float`, `np.complex`, `np.str`, and `np.int` is expired (introduces NumPy 1.20).
>
> (c) [NumPy 1.24 release notes](https://numpy.org/devdocs/release/1.24.0-notes.html)

`np.bool` is back in NumPy 2.0, so the rule does not change it.

### ❌ Incorrect

```py
import numpy as np
from numpy import float

np.array(a, dtype=np.int)
```

### ✅ Correct

```py
import numpy as np

np.array(a, dtype=int)
```

## apply-isin

`np.in1d` is removed in NumPy 2.4. `in1d` always returns a flat array, so the rule adds `.ravel()`.

> `in1d`: Use `np.isin` instead.
>
> (c) [NumPy 2.0 migration guide](https://numpy.org/devdocs/numpy_2_0_migration_guide.html#main-namespace)

### ❌ Incorrect

```py
import numpy as np

np.in1d(a, b)
```

### ✅ Correct

```py
import numpy as np

np.isin(a, b).ravel()
```
