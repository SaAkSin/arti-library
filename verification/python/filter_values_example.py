stock = [("north", 4), ("east", 0), ("south", 3)]
available = [entry for entry in stock if entry[1] > 0]

print(available)
