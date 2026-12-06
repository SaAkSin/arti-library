class Cell:
    value = 0

box = Cell()
print([(box := Cell()).value for box.value in (6,)])
