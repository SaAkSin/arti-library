class Meter:
    @property
    def reading(self):
        return 21


print(Meter.reading.__name__)
