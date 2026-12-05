rate = 10


def with_tax(price, rate=rate):
    return price + price * rate // 100


rate = 20
print(with_tax(1000))  # 1100
