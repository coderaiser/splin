# convert-ok-to-match

> Use 't.match()' instead of 't.ok()'

## Example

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

## Disable

```toml
[rules]
"tapify/convert-ok-to-match" = "off"
```
