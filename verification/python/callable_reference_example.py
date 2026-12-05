print(list(map(len, ["a", "bb", "ccc"])))  # [1, 2, 3]


class Greeter:
    def __init__(self, name):
        self.name = name

    def hello(self, other):
        return f"{self.name}->{other}"


hello = Greeter("a").hello
print(list(map(hello, ["b", "c"])))
