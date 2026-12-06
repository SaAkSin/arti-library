def labels():
    slot = 4
    yield "D%d" % slot
    slot += 3
    yield "D%d" % slot


rows = labels()
print(next(rows))
print(next(rows))
print(next(rows, "끝"))
