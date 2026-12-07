import threading


def mark(registry, key):
    registry[key] = "완료"


registry = {}
copy = registry.copy()
first = threading.Thread(target=mark, args=(registry, "공유"))
second = threading.Thread(target=mark, args=(copy, "복사"))
first.start()
second.start()
first.join()
second.join()
print("원본", ", ".join(registry))
print("복사본", ", ".join(copy))
