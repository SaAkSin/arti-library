def continue_present(value, next_step):
    return None if value is None else next_step(value)


def reserve(count):
    return None if count < 0 else count


calls = []


def describe(count):
    calls.append(count)
    return f"칸 {count}"


for first in [0, -1, None]:
    result = continue_present(continue_present(first, reserve), describe)
    print(result, len(calls))
