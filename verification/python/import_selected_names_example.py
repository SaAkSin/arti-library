import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="arti-python-modules-") as folder:
    work = Path(folder)
    fixture = work / "reader.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''from selected_labels import title

print(title())
print("batch" in globals())
''', encoding="utf-8")
    fixture = work / "selected_labels.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''print("모듈 초기화")

def title():
    return "배송표"

def batch():
    return 7
''', encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(work / "reader.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
