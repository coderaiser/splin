import subprocess
from subprocess import PIPE, run

subprocess.run(['a'], capture_output=True)
run(['a'], capture_output=True, check=True)
