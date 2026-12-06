steps = ["A", "B", "A"]
print(",".join(steps))
print(steps[1])
try:
    print(steps[8])
except IndexError:
    print("out-of-range")
