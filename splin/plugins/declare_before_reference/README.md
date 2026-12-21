# declare-before-reference

> Declare a name before the code that reads it

The rule looks at the body of a module or of a function. A read inside of a `def`, a `class`, a `lambda`, a comprehension or an annotation is fine.

The fix moves an import, a constant, or a `def` with no decorators, defaults and annotations. Any other declaration is only reported.

### ❌ Incorrect

```py
os.getcwd()
import os
```

### ✅ Correct

```py
import os
os.getcwd()
```
