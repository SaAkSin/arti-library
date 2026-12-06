built = []


def build_label(desk):
    built.append(desk)
    return "D%d" % desk


labels = (build_label(desk) for desk in [4, 6, 8])
print(len(built))
print("%s %d" % (next(labels), len(built)))
print("%s %d" % (next(labels), len(built)))
