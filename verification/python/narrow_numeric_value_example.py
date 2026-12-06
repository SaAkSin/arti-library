import struct

measurement = -12.75
print(int(measurement), round(measurement), round(2.5))
for value in (-128, 127, 128):
    try:
        encoded = struct.pack("b", value)
        print(struct.unpack("b", encoded)[0])
    except struct.error:
        print("out-of-range")
