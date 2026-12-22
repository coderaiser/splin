import subprocess
from subprocess import PIPE, run

subprocess.run(['a'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
run(['a'], stdout=PIPE, check=True, stderr=PIPE)
