# subprocess

## apply-capture-output

`capture_output=True` sets both pipes.

### ❌ Incorrect

```py
import subprocess
from subprocess import PIPE, run

subprocess.run(['a'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
run(['a'], stdout=PIPE, check=True, stderr=PIPE)
```

### ✅ Correct

```py
import subprocess
from subprocess import PIPE, run

subprocess.run(['a'], capture_output=True)
run(['a'], capture_output=True, check=True)
```
