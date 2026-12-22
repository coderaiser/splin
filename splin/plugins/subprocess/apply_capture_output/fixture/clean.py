import subprocess

subprocess.run(['a'], stdout=subprocess.PIPE)
subprocess.run(['a'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
subprocess.Popen(['a'], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
