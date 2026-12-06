def seat_label(row, seat, mode):
    return "{}-{}:{}".format(row, seat, mode)


row = ("B",)
seat_and_mode = (4, "긴급")
print(seat_label(*row, *seat_and_mode))
