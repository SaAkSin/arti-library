def sum_rows_tail(left, total):
    if left <= 0:
        return total
    return sum_rows_tail(left - 1, total + left)


def sum_rows_loop(left, total):
    while left > 0:
        total += left
        left -= 1
    return total


print(sum_rows_tail(0, 3), sum_rows_tail(4, 3), sum_rows_loop(4, 3))
