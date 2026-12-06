first = ["A", "B"]
steps = [*first, *["A"]]
base = {"mode": "draft", "limit": 3}
override = {"mode": "ready"}
options = {**base, **override}
print(steps)
print(options["mode"], options["limit"], base["mode"])
