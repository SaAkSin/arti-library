phase = 2 + 3j
payload = b"reading"
print(hasattr(phase, "__complex__"), hasattr(payload, "__bytes__"))
