class Rack:
    def __init__(self, code, capacity):
        self.code = code
        self.capacity = capacity


rack = Rack("서가 A", 12)
print("%s %d" % (rack.code, rack.capacity))
