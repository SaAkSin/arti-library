fragments = [["우편", "택배"], ["직접"]]
print([*batch for batch in fragments])
print(sorted({*batch for batch in fragments}))
print(tuple((*batch for batch in fragments)))
