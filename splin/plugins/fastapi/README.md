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

## apply-examples

> `example` is deprecated. The OpenAPI schema gets `examples`. Needs FastAPI 0.100.0 or later.

See [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/).

### ❌ Incorrect

```py
from fastapi import Body

a = Body(example={'name': 'Bob'})
```

### ✅ Correct

```py
from fastapi import Body

a = Body(examples=[{'name': 'Bob'}])
```
