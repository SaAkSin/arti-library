import sys
import types
from importlib.machinery import ModuleSpec

class CatalogLoader:
    def load_module(self, name):
        module = types.ModuleType(name)
        sys.modules[name] = module
        module.channel = "이전 로더"
        return module

class CatalogFinder:
    def find_spec(self, fullname, path=None, target=None):
        if fullname == "pending_catalog_fixture":
            return ModuleSpec(fullname, CatalogLoader())
        return None

sys.meta_path.insert(0, CatalogFinder())
try:
    import pending_catalog_fixture
except (AttributeError, ImportError) as error:
    print(type(error).__name__)
else:
    print(pending_catalog_fixture.channel)
