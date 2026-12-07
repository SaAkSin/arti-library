import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="arti-python-modules-") as folder:
    work = Path(folder)
    fixture = work / "reader.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''import label_page
import label_page

print(label_page.title())
''', encoding="utf-8")
    fixture = work / "label_page.py"
    fixture.parent.mkdir(parents=True, exist_ok=True)
    fixture.write_text('''print("모듈 초기화")

def title():
    return "배송표"

if __name__ == "__main__":
    print("직접 실행")
''', encoding="utf-8")
    result = subprocess.run(
        [sys.executable, str(work / "reader.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
    result = subprocess.run(
        [sys.executable, str(work / "label_page.py")], cwd=work,
        check=True, capture_output=True, text=True,
    )
    print(result.stdout, end="")
