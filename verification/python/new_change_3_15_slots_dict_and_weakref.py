class Section(tuple):
    __slots__ = ("__dict__", "__weakref__")

item = Section(("표",))
item.order = 2
print(item.order)
