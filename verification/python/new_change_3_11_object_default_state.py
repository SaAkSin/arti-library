class Recording:
    __slots__ = ("length",)

clip = Recording()
clip.length = 11
print(clip.__getstate__())
