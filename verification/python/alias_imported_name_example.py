import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="arti-python-modules-") as folder:
    work = Path(folder)
    fixture = work / "reader.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''from inbound_labels import title as inbound_title
from outbound_labels import title as outbound_title

print(inbound_title(), "/", outbound_title())
''', encoding="utf-8")
    fixture = work / "inbound_labels.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''def title():
    return "입고"
''', encoding="utf-8")
    fixture = work / "outbound_labels.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''def title():
    return "출고"
''', encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(work / "reader.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
