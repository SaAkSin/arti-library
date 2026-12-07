import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="arti-python-modules-") as folder:
    work = Path(folder)
    fixture = work / "reader.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''# parcel_labels/__init__.py에는 from ._formatting import label를 둡니다.
from parcel_labels import label
from parcel_labels._formatting import label as original

print(label(), label is original)
''', encoding="utf-8")
    fixture = work / "parcel_labels/__init__.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''from ._formatting import label
__all__ = ["label"]
''', encoding="utf-8")
    fixture = work / "parcel_labels/_formatting.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''def label():
    return "배송표"
''', encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(work / "reader.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
