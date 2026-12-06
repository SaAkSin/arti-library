def remaining_slots(reserved):
    if reserved > 4:
        return ("failed", "예약 상한 초과")
    return ("ok", 4 - reserved)

for reserved in (4, 5):
    status, result = remaining_slots(reserved)
    if status == "ok":
        print("성공:", result)
    else:
        print("실패:", result)
