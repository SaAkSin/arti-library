def find_seat():
    for row in (1, 2):
        for seat in (1, 2, 3):
            print(f"{row}:{seat}")
            if row == 1 and seat == 2:
                return row, seat


result = find_seat()
print("반복 다음", result)
