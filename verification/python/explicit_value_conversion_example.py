for raw in ("42", "0", "broken", ""):
    try:
        print(int(raw))
    except ValueError:
        print("invalid")
print(type(str(42)).__name__)
