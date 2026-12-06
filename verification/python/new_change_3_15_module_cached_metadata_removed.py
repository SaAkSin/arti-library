import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    Path(directory, "midnight_catalog_fixture.py").write_text("COUNT = 4", encoding="utf8")
    sys.path.insert(0, directory)
    import midnight_catalog_fixture
    print("__cached__" in vars(midnight_catalog_fixture), bool(midnight_catalog_fixture.__spec__.cached))
