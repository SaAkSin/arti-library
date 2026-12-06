class ShelfTag:
    def __init__(self, label):
        self.label = label

    def __repr__(self):
        return "ShelfTag(" + repr(self.label) + ")"


print(repr(ShelfTag("저온")))
