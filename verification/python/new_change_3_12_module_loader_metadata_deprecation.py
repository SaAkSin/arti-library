from types import ModuleType

catalog = ModuleType("catalog")
catalog.__loader__ = object()
print(catalog.__loader__ is not None)
