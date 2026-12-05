def multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply


triple = multiplier(3)
print(triple(5))  # 15
