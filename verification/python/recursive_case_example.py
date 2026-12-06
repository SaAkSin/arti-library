def count_crates(remaining):
    if remaining <= 0:
        return 0
    return 1 + count_crates(remaining - 1)


print(count_crates(0), count_crates(4))
