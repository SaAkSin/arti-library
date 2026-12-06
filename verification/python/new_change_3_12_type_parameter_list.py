class Portion[Entry]:
    pass

def first[Value](items: list[Value]) -> Value:
    return items[0]

print(Portion.__type_params__[0].__name__, first.__type_params__[0].__name__)
print(first(["첫 항목"]), "Value" in globals())
