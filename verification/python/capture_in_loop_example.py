printers = [lambda n=n: n for n in [1, 2, 3]]
print([p() for p in printers])  # [1, 2, 3]
