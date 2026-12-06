class Sheet:
    pass

class Visit:
    pass

for slot in ("__dict__", "__weakref__"):
    print(vars(Sheet)[slot] is vars(Visit)[slot])
