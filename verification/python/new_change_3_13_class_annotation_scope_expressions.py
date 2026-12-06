class Limits[Entry]:
    type Resolver = lambda: Entry
    type Sequence = [Entry for _ in range(2)]

print(Limits.Resolver.__value__().__name__)
print([item.__name__ for item in Limits.Sequence.__value__])
