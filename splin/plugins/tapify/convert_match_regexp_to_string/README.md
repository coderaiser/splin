# convert-match-regexp-to-string

> t.match should be used with string pattern

## Example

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

## Disable

```toml
[rules]
"tapify/convert-match-regexp-to-string" = "off"
```
