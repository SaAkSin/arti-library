import importlib.abc
import sys

class CatalogFinder:
    def find_module(self, fullname, path=None):
        if fullname == "_library_sample_vector":
            print("옛 탐색기 호출")
        return None

sys.meta_path.insert(0, CatalogFinder())
try:
    import _library_sample_vector
except ModuleNotFoundError:
    print("검색 종료")
