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

## remove-useless-regexp

> A pattern with no special characters needs no `re`

### ❌ Incorrect

```py
import re

if re.search('abc', s):
    pass
x = re.sub('a', 'b', s)
```

### ✅ Correct

```py
import re

if 'abc' in s:
    pass
x = s.replace('a', 'b')
```

## remove-duplicates-from-character-class

> `[aab]` is `[ab]`

### ❌ Incorrect

```py
import re

x = re.findall('[aab]+', s)
y = re.compile(r'[^xx]')
```

### ✅ Correct

```py
import re

x = re.findall('[ab]+', s)
y = re.compile(r'[^x]')
```

## remove-useless-group

> A group of one letter groups nothing

### ❌ Incorrect

```py
import re

x = re.compile('(?:a)+b')
```

### ✅ Correct

```py
import re

x = re.compile('a+b')
```

## remove-useless-escape

> These characters need no escape

### ❌ Incorrect

```py
import re

x = re.compile(r'a\:b\/c')
```

### ✅ Correct

```py
import re

x = re.compile(r'a:b/c')
```
