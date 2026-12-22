# datetime

## apply-utc

`datetime.UTC` is an alias of `datetime.timezone.utc`. Needs Python 3.11 or later.

### ❌ Incorrect

```py
import datetime
from datetime import timezone

a = datetime.timezone.utc


class A:
    b = timezone.utc
```

### ✅ Correct

```py
import datetime
from datetime import timezone, UTC

a = datetime.UTC


class A:
    b = UTC
```
