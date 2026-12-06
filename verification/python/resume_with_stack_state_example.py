def read_area(prefix):
    area = "B"
    slot = yield prefix + area
    return prefix + area + slot


def label_flow():
    prefix = "D"
    label = yield from read_area(prefix)
    return label + ":완료"


flow = label_flow()
print(next(flow))
try:
    flow.send("7")
except StopIteration as end:
    print(end.value)
