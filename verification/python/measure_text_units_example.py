text = "A한😀e\u0301"
print(len(text.encode("utf-8")), len(text.encode("utf-16-le")) // 2, len(text))
print(text[1], [hex(ord(point)) for point in text[-2:]])
