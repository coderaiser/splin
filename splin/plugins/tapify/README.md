# tapify

Rules for tapify test files.

## Rules

- ✅ [add-args](#add-args)
- ✅ [add-t-end](#add-t-end)
- ✅ [apply-assertions-order](#apply-assertions-order)
- ✅ [convert-called-with-args](#convert-called-with-args)
- ✅ [convert-called-with-no-args-to-called-with](#convert-called-with-no-args-to-called-with)
- ✅ [convert-called-with-to-called-with-no-args](#convert-called-with-to-called-with-no-args)
- ✅ [convert-deep-equal-to-equal](#convert-deep-equal-to-equal)
- ✅ [convert-equal-to-called-once](#convert-equal-to-called-once)
- ✅ [convert-equal-to-deep-equal](#convert-equal-to-deep-equal)
- ✅ [convert-equal-to-not-ok](#convert-equal-to-not-ok)
- ✅ [convert-equal-to-ok](#convert-equal-to-ok)
- ✅ [convert-equals-to-equal](#convert-equals-to-equal)
- ✅ [convert-match-regexp-to-string](#convert-match-regexp-to-string)
- ✅ [convert-ok-to-called-with](#convert-ok-to-called-with)
- ✅ [convert-ok-to-match](#convert-ok-to-match)
- ✅ [convert-ok-to-not-ok](#convert-ok-to-not-ok)
- ✅ [convert-ok-to-pass](#convert-ok-to-pass)
- ✅ [declare](#declare)
- ✅ [extract-result-from-assertion](#extract-result-from-assertion)
- ✅ [move-t-end-inside-with](#move-t-end-inside-with)
- ✅ [remove-default-messages](#remove-default-messages)
- ✅ [remove-only](#remove-only)
- ✅ [remove-skip](#remove-skip)
- ✅ [remove-useless-condition](#remove-useless-condition)
- ✅ [remove-useless-not-called-args](#remove-useless-not-called-args)
- ✅ [remove-useless-prefix](#remove-useless-prefix)
- ✅ [remove-useless-t-end](#remove-useless-t-end)
- ✅ [remove-useless-undefined](#remove-useless-undefined)
- ✅ [switch-expected-with-result](#switch-expected-with-result)
- ✅ [sync-with-name](#sync-with-name)
- ✅ [apply-stub](#apply-stub)
- ✅ [apply-with-name](#apply-with-name)
- ✅ [extract-args-from-called-with](#extract-args-from-called-with)
- ✅ [convert-equal-length-to-match-string](#convert-equal-length-to-match-string)

## Configuration

The default config turns the plugin on for `*.spec.py` files:

```toml
[match]
"*.spec.py" = { "tapify" = "on" }
```

## add-args
> Argument 't' is missing

### ❌ Incorrect

```py
@test('a: b')
def _():
    t.end()
```

### ✅ Correct

```py
@test('a: b')
def _(t):
    t.end()
```

## add-t-end
> 't.end()' is missing at the end of the test

### ❌ Incorrect

```py
@test("a: b")
def _(t):
    t.equal(1, 1)


@test.only("c: d", timeout=1)
def _(t):
    t.ok(1)
```

### ✅ Correct

```py
@test("a: b")
def _(t):
    t.equal(1, 1)
    t.end()


@test.only("c: d", timeout=1)
def _(t):
    t.ok(1)
    t.end()
```

## apply-assertions-order
> Use the assertion before the other statements and 't.end()'

### ❌ Incorrect

```py
def f(t):
    t.equal(1, 1)
    cleanup()
    t.end()
```

### ✅ Correct

```py
def f(t):
    cleanup()
    t.equal(1, 1)
    t.end()
```

## convert-deep-equal-to-equal
> Use t.equal when you compare with a primitive

### ❌ Incorrect

```py
t.deep_equal(a, 5)
t.deep_equal(a, 'x', 'message')
t.deep_equal(a, None)
```

### ✅ Correct

```py
t.equal(a, 5)
t.equal(a, 'x', 'message')
t.equal(a, None)
```

## convert-equal-to-deep-equal
> Use 't.deep_equal()' when comparing Objects an Arrays

### ❌ Incorrect

```py
t.equal(a, [1])
t.equal({}, a, 'message')
t.equal(a, (1, 2))
```

### ✅ Correct

```py
t.deep_equal(a, [1])
t.deep_equal({}, a, 'message')
t.deep_equal(a, (1, 2))
```

## convert-equal-to-not-ok
> Use t.not_ok when you compare with None, False or an empty string

### ❌ Incorrect

```py
t.equal(a, None)
t.equal(a, False)
t.equal(a, "")
t.equal(a, '')
```

### ✅ Correct

```py
t.not_ok(a)
t.not_ok(a)
t.not_ok(a)
t.not_ok(a)
```

## convert-equal-to-ok
> Use t.ok when you compare with True

### ❌ Incorrect

```py
t.equal(a, True)
```

### ✅ Correct

```py
t.ok(a)
```

## convert-match-regexp-to-string
> t.match should be used with string pattern

### ❌ Incorrect

```py
t.match(result, re.compile('hello'))
t.match(result, re.compile('hello'), 'world')
t.match(result, re.compile(r'hello'))
t.match(result, re.compile("hello world"), 'world')
```

### ✅ Correct

```py
t.match(result, 'hello')
t.match(result, 'hello', 'world')
t.match(result, r'hello')
t.match(result, "hello world", 'world')
```

## convert-ok-to-match
> Use 't.match()' instead of 't.ok()'

### ❌ Incorrect

```py
t.ok(re.search('^Cannot read config file', message))
t.ok(re.search('^ENOENT: no such file or directory', body), 'should return error')
```

### ✅ Correct

```py
t.match(message, '^Cannot read config file')
t.match(body, '^ENOENT: no such file or directory', 'should return error')
```

## convert-ok-to-not-ok
> Use t.not_ok when you check a negation

### ❌ Incorrect

```py
t.ok(not a)
t.ok(a == None)
```

### ✅ Correct

```py
t.not_ok(a)
t.not_ok(a)
```

## convert-ok-to-pass
> Use 't.pass_()' instead of 't.ok()'

### ❌ Incorrect

```py
t.ok(True)
```

### ✅ Correct

```py
t.pass_()
```

## declare
> Declare 'test' and 'stub', it referenced but not defined: insert the import for it

### ❌ Incorrect

```py
@test('a: b')
def _(t):
    t.end()
```

### ✅ Correct

```py
from tapify import test
@test('a: b')
def _(t):
    t.end()
```

## extract-result-from-assertion
> Extract result from assertion

### ❌ Incorrect

```py
def f(t):
    t.equal(g(1), 2)
    t.deep_equal(a, [1, 2])
    t.end()
```

### ✅ Correct

```py
def f(t):
    result = g(1)
    t.equal(result, 2)
    expected = [1, 2]
    t.deep_equal(a, expected)
    t.end()
```

## move-t-end-inside-with
> Move 't.end()' inside the 'with' block

### ❌ Incorrect

```py
@test('a: b')
def _(t):
    with tempfile.TemporaryDirectory() as name:
        t.ok(name)
    t.end()
```

### ✅ Correct

```py
@test('a: b')
def _(t):
    with tempfile.TemporaryDirectory() as name:
        t.ok(name)
        t.end()
```

## remove-default-messages
> Do not pass a default message to an operator

### ❌ Incorrect

```py
t.ok(a, 'should be truthy')
t.equal(a, b, "should equal")
t.not_match(a, b, 'should not match')
```

### ✅ Correct

```py
t.ok(a)
t.equal(a, b)
t.not_match(a, b)
```

## remove-only
> Remove 'test.only'

### ❌ Incorrect

```py
@test.only('a: b')
def _(t):
    t.end()
```

### ✅ Correct

```py
@test('a: b')
def _(t):
    t.end()
```

## remove-skip
> Remove "test.skip"

### ❌ Incorrect

```py
@test.skip('a: b')
def _(t):
    t.end()
```

### ✅ Correct

```py
@test('a: b')
def _(t):
    t.end()
```

## remove-useless-condition
> Remove a useless condition

### ❌ Incorrect

```py
t.ok(a != None)
t.not_ok(a == None)
t.ok(a != False)
t.not_ok(a == False)
```

### ✅ Correct

```py
t.ok(a)
t.not_ok(a)
t.ok(a)
t.not_ok(a)
```

## remove-useless-prefix
> Remove the useless 'tapify.' prefix

### ❌ Incorrect

```py
import tapify


@tapify.test('a: b')
def _(t):
    t.end()
```

### ✅ Correct

```py
from tapify import test


@test('a: b')
def _(t):
    t.end()
```

## remove-useless-t-end
> Avoid useless 't.end()'

### ❌ Incorrect

```py
def f(t):
    t.equal(1, 1)
    t.end()
    t.end()
```

### ✅ Correct

```py
def f(t):
    t.equal(1, 1)
    t.end()
```

## switch-expected-with-result
> Put "result" before "expected"

### ❌ Incorrect

```py
t.equal(expected, a)
t.equal(expected, a, "message")
```

### ✅ Correct

```py
t.equal(a, expected)
t.equal(a, expected, "message")
```

## convert-equals-to-equal
> Use 't.equal()' instead of 't.equals()'

### ❌ Incorrect

```py
def f(t):
    t.equals(a, b)
    t.equals(a, b, 'x')
```

### ✅ Correct

```py
def f(t):
    t.equal(a, b)
    t.equal(a, b, 'x')
```

## remove-useless-undefined
> Avoid useless 'returns(None)'

### ❌ Incorrect

```py
fn = stub().returns(None)
```

### ✅ Correct

```py
fn = stub()
```

## remove-useless-not-called-args
> Remove useless 'not_called' args

### ❌ Incorrect

```py
def f(t):
    t.not_called(fn, [])
    t.not_called(fn, [1])
```

### ✅ Correct

```py
def f(t):
    t.not_called(fn)
    t.not_called(fn)
```

## convert-equal-to-called-once
> Use 't.called_once()' instead of 't.equal()'

### ❌ Incorrect

```py
def f(t):
    t.equal(fn.call_count, 1)
    t.equal(fn.call_count, 1, 'x')
```

### ✅ Correct

```py
def f(t):
    t.called_once(fn)
    t.called_once(fn, 'x')
```

## convert-called-with-to-called-with-no-args
> Use 't.called_with_no_args()' when arguments are absent

### ❌ Incorrect

```py
def f(t):
    t.called_with(fn)
    t.called_with(fn, [])
    t.called_with(fn, [], 'x')
```

### ✅ Correct

```py
def f(t):
    t.called_with_no_args(fn)
    t.called_with_no_args(fn)
    t.called_with_no_args(fn, 'x')
```

## convert-called-with-no-args-to-called-with
> Use 't.called_with()' when arguments are present

### ❌ Incorrect

```py
def f(t):
    t.called_with_no_args(fn, [1])
    t.called_with_no_args(fn, [1], 'x')
```

### ✅ Correct

```py
def f(t):
    t.called_with(fn, [1])
    t.called_with(fn, [1], 'x')
```

## convert-ok-to-called-with
> Use a stub operator instead of 't.ok()'

### ❌ Incorrect

```py
def f(t):
    t.ok(fn.called_with())
    t.ok(fn.called_with(1), 'x')
    t.not_ok(fn.called)
```

### ✅ Correct

```py
def f(t):
    t.called_with_no_args(fn)
    t.called_with(fn, [1], 'x')
    t.not_called(fn)
```

## convert-called-with-args
> Use a list as args to 'called_with()'

### ❌ Incorrect

```py
def f(t):
    t.called_with(fn, 1)
    t.called_with(fn, 'a', 'x')
```

### ✅ Correct

```py
def f(t):
    t.called_with(fn, [1])
    t.called_with(fn, ['a'], 'x')
```

## sync-with-name
> 'stub().with_name()' should be synced with the variable name

### ❌ Incorrect

```py
fn = stub().with_name('other')
```

### ✅ Correct

```py
fn = stub().with_name('fn')
```

## apply-stub
> Use 'stub()' instead of creating a function

### ❌ Incorrect

```py
def fn():
    pass
```

### ✅ Correct

```py
fn = stub()
```

## apply-with-name
> 'stub().with_name()' should be used

### ❌ Incorrect

```py
a = stub()
b = stub()
t.called_before(a, b)
```

### ✅ Correct

```py
a = stub().with_name('a')
b = stub().with_name('b')
t.called_before(a, b)
```

## extract-args-from-called-with
> Extract 'args' from 't.called_with()'

### ❌ Incorrect

```py
t.called_with(fn, [{'a': 1}])
```

### ✅ Correct

```py
args = [{'a': 1}]
t.called_with(fn, args)
```

## convert-equal-length-to-match-string
> Use 't.match()' instead of 't.equal()'

### ❌ Incorrect

```py
count = len(re.findall('a+', text))
t.equal(count, 1)
```

### ✅ Correct

```py
t.match(text, re.compile('a+'))
```
