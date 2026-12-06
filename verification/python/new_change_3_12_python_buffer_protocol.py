class Segment:
    def __buffer__(self, flags):
        return memoryview(b"catalog")

print(memoryview(Segment()).tobytes())
