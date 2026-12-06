def combine(values):
    return 1 + values[2]

positions = combine.__code__.co_positions()
print(any(col_start is not None and col_end > col_start
          for _, _, col_start, col_end in positions))
