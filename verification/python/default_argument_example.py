def add_mark(marks=[]):
    if marks is None:
        return "없음"
    marks.append("표시")
    return len(marks)


print("%d %d %s %d %d" % (add_mark(), add_mark(), add_mark(None), add_mark([]), add_mark()))
