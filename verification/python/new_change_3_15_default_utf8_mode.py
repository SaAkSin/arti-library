import os
import subprocess
import sys

environment = dict(os.environ, LC_ALL="C.UTF-8")
environment.pop("PYTHONUTF8", None)
child = subprocess.run(
    [sys.executable, "-c", "import sys; print(sys.flags.utf8_mode)"],
    env=environment, capture_output=True, text=True, check=True,
)
print(child.stdout.strip())
