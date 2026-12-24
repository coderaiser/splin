# asyncio

## add-missing-await

> Await a coroutine whose result nothing takes, inside of `async def`. The rule knows `async def` of the file, methods called on `self`, and `asyncio.sleep`, `gather`, `wait`, `wait_for`.

### ❌ Incorrect

```py
async def main():
    asyncio.sleep(1)
```

### ✅ Correct

```py
async def main():
    await asyncio.sleep(1)
```

## remove-useless-async

> Remove `async` from a private function that waits for nothing, together with the `await` of its calls. A function that is used in another way is left as it is.

### ❌ Incorrect

```py
async def _one():
    return 1


async def main():
    await _one()
```

### ✅ Correct

```py
def _one():
    return 1


async def main():
    _one()
```

## add-missing-async

> Add `async` to a function that uses `await`.

### ❌ Incorrect

```py
def f():
    await g()
```

### ✅ Correct

```py
async def f():
    await g()
```

## remove-useless-await

> A literal cannot be awaited

### ❌ Incorrect

```py
async def f():
    a = await 1
    b = await None
    c = await [1]
```

### ✅ Correct

```py
async def f():
    a = 1
    b = None
    c = [1]
```
