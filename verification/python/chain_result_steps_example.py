from dataclasses import dataclass


@dataclass(frozen=True)
class Success:
    value: int | str


@dataclass(frozen=True)
class Failure:
    error: str


def continue_success(result, next_step):
    return result if isinstance(result, Failure) else next_step(result.value)


def reserve(count):
    return Failure("재고 부족") if count > 2 else Success(count)


labels = []


def label(count):
    labels.append(count)
    return Success(f"묶음 {count}")


for start in [Success(2), Success(3), Failure("주문 없음")]:
    result = continue_success(continue_success(start, reserve), label)
    print(result.error if isinstance(result, Failure) else result.value, len(labels))
