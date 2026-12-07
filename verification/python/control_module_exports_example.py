import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="arti-python-modules-") as folder:
    work = Path(folder)
    fixture = work / "reader.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''from public_labels import *

print(title())
print("_raw" in globals())

from public_labels import _raw

print(_raw())
''', encoding="utf-8")
    fixture = work / "public_labels.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''__all__ = ["title"]

def _raw():
    return "A-7"

def title():
    return "배송표 " + _raw()
''', encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(work / "reader.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
