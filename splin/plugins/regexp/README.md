# regexp

## apply-starts-with

> A pattern with no special characters is a prefix

### ❌ Incorrect

```py
import re

if re.match('abc', s):
    pass
x = not re.match(r'^abc', s.name)
```

### ✅ Correct

```py
import re

if s.startswith('abc'):
    pass
x = not s.name.startswith('abc')
```

## apply-ends-with

> A pattern with a `\Z` at the end is a suffix

### ❌ Incorrect

```py
import re

if re.search(r'abc\Z', s):
    pass
```

### ✅ Correct

```py
import re

if s.endswith('abc'):
    pass
```
