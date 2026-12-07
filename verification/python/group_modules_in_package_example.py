import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="arti-python-modules-") as folder:
    work = Path(folder)
    fixture = work / "reader.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''from parcel_tools.labels import title
from parcel_tools.counts import package_count

print(title(), package_count())
''', encoding="utf-8")
    fixture = work / "parcel_tools/__init__.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''
''', encoding="utf-8")
    fixture = work / "parcel_tools/labels.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''def title():
    return "배송표"
''', encoding="utf-8")
    fixture = work / "parcel_tools/counts.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''def package_count():
    return 2
''', encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(work / "reader.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
