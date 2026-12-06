def check():
    count = 1
    first = locals()
    count = 4
    second = locals()
    print(first is second, first["count"], second["count"])

check()
