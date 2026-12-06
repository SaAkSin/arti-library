import importlib.machinery
import warnings

namespace = {
    "__name__": "pkg.member",
    "__package__": "unrelated",
    "__spec__": importlib.machinery.ModuleSpec("pkg.member", loader=None),
}
with warnings.catch_warnings(record=True) as captured:
    warnings.simplefilter("always")
    try:
        exec("from . import sample_kiosk", namespace)
    except ImportError:
        print([entry.category.__name__ for entry in captured])
