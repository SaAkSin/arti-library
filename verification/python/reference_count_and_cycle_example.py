import gc
import weakref


class Reading:
    def __init__(self):
        self.partner = None


active = gc.isenabled()
gc.disable()
try:
    east = Reading()
    west = Reading()
    east.partner = west
    west.partner = east
    observer = weakref.ref(east)
    del east, west

    print("순환 남음:", observer() is not None)
    gc.collect()
    print("순환 정리:", observer() is None)
finally:
    if active:
        gc.enable()
