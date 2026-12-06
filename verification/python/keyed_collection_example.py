routes = {"pending": None, 7: "draft", 7.0: "ready"}
print(routes[7])
print("pending" in routes, routes.get("pending"))
print("unknown" in routes, routes.get("unknown"))
try:
    print(routes["unknown"])
except KeyError:
    print("missing-key")
