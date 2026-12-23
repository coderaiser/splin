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
