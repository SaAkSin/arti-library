printers = [lambda: n for n in [1, 2, 3]]
print([p() for p in printers])
