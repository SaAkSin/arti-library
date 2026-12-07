def wrap_reading[T](payload: T) -> T:
    return payload


print(wrap_reading(4) + 3)
print(wrap_reading("north").upper())
