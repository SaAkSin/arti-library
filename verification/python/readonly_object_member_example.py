class Parcel:
    def __init__(self):
        self._bin = {"stock": 2}

    @property
    def bin(self):
        return self._bin


parcel = Parcel()
parcel.bin["stock"] += 1
print(parcel.bin["stock"])
try:
    parcel.bin = {"stock": 0}
except AttributeError:
    print("재대입 거부")
