import sys


def count_rows_tail(left, total):
    if left <= 0:
        return total
    return count_rows_tail(left - 1, total + 1)


sys.setrecursionlimit(150)
try:
    count_rows_tail(500, 0)
except RecursionError:
    print("재귀 한도")
