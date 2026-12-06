class Weight:
    def __init__(self, grams):
        self.grams = grams

    def plus(self, other):
        return Weight(self.grams + other.grams)

    def __add__(self, other):
        return self.plus(other)


left = Weight(250)
right = Weight(90)
print("%d %d %d" % ((left + right).grams, left.plus(right).grams, left.grams))
