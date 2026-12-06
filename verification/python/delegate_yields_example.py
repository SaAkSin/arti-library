def desk_slots():
    yield "D4"
    yield "D7"
    return 2


def shipment_slots():
    count = yield from desk_slots()
    yield "창구 수=%d" % count
    return "목록 완료"


slots = shipment_slots()
print(next(slots))
print(next(slots))
print(next(slots))
try:
    next(slots)
except StopIteration as end:
    print(end.value)
