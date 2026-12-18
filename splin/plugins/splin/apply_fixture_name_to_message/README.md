# apply-fixture-name-to-message

> Apply the name of the fixture to the title of the test: the title ends with `: <fixture>`.

A test calls `t.report()`, `t.no_report()`, `t.transform()` or `t.no_transform()` with the name of a fixture. The title of the test names that fixture. A title that ends with `: <fixture>`, or has `: <fixture>: ` in the middle, is correct.

The rule changes the last part of the title. It keeps the kind of the test: `report`, `no report`, `transform` or `no transform`.

## Example

### ❌ Incorrect

```py
@test('flatlint: convert-comma-to-semicolon: no report: xxx')
def _(t):
    t.no_report('array')
    t.end()
```

```py
@test('splin/add-path-arg-to-fix: report from_keys')
def _(t):
    t.report('from_keys', "Add 'path' argument to 'fix'")
    t.end()
```

### ✅ Correct

```py
@test('flatlint: convert-comma-to-semicolon: no report: array')
def _(t):
    t.no_report('array')
    t.end()
```

```py
@test('splin/add-path-arg-to-fix: report: from_keys')
def _(t):
    t.report('from_keys', "Add 'path' argument to 'fix'")
    t.end()
```

## Not reported

- A title with `: <fixture>: ` in the middle.
- A fixture with the name `report` or `transform`, an empty name, or a name with `)`.
- A name that is not a plain string: a variable, an f-string or bytes.
- A test with no `@test('...')`, `@test.only('...')` or `@test.skip('...')` decorator, or a title that is not a plain string or is empty.

## Configuration

```toml
[rules]
"splin/apply-fixture-name-to-message" = "on"
```
