def reserve_value():
    print("대체")
    return "미정"


for value in (0, "", False, None):
    chosen = value if value is not None else reserve_value()
    print(repr(chosen))
