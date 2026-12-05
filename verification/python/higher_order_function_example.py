def apply_twice(f, x):
    return f(f(x))


print(apply_twice(lambda n: n + 3, 1))  # 7
