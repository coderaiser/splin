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
