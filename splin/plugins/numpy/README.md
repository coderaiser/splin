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
