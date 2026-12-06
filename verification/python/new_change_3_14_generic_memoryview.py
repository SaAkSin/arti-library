annotation = memoryview[int]
print(annotation.__origin__.__name__, annotation.__args__[0].__name__)
