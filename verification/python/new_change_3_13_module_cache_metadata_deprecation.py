from types import ModuleType

catalog = ModuleType("catalog")
catalog.__cached__ = "catalog.cache"
print(catalog.__cached__)
