class Row(tuple):
    __slots__ = ("source",)

row = Row(("번호", 4))
row.source = "색인"
print(row[1], row.source)
