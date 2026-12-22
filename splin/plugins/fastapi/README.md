# fastapi

## apply-pattern

> `regex` is deprecated in FastAPI 0.100.0.

See [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/).

### ❌ Incorrect

```py
from fastapi import Query
from fastapi import params

a = Query(None, regex='^a$')
b = params.Path(regex='^b$')
```

### ✅ Correct

```py
from fastapi import Query
from fastapi import params

a = Query(None, pattern='^a$')
b = params.Path(pattern='^b$')
```
