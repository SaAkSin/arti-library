from functools import reduce


def add_charge(balance, charge):
    return balance + charge


print(reduce(add_charge, [4, 3, 2], 10), reduce(add_charge, [], 10))
