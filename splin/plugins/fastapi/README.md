# fastapi

## apply-pattern

`regex` is deprecated in FastAPI 0.100.0.

> The parameter `regex` has been deprecated and replaced by `pattern`.
>
> (c) [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/)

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

`example` is deprecated. The OpenAPI schema gets `examples`. Needs FastAPI 0.100.0 or later.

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

## apply-json-schema-extra

Unknown arguments raise `TypeError` since FastAPI 0.155.0.

> Unknown keyword arguments now raise `TypeError`.
>
> (c) [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/)

### ❌ Incorrect

```py
from fastapi import Query

a = Query(None, widget='select', order=1, title='A')
```

### ✅ Correct

```py
from fastapi import Query

a = Query(None, json_schema_extra={'widget': 'select', 'order': 1}, title='A')
```
