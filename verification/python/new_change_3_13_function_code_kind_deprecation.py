def regular():
    return 1

def yielding():
    yield 8

regular.__code__ = yielding.__code__
print(next(regular()))
