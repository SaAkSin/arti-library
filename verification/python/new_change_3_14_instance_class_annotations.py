class Archive:
    code: str

print(hasattr(Archive(), "__annotations__"), hasattr(Archive, "__annotations__"))
