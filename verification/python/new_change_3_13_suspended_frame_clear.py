def samples():
    yield 3

stream = samples()
next(stream)
try:
    stream.gi_frame.clear()
except RuntimeError:
    print("프레임 보호")
else:
    print("프레임 정리")
finally:
    stream.close()
