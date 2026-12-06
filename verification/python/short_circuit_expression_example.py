def scan_label():
    print("스캔")
    return "라벨"


available = False
print(available and scan_label())
print(not available or scan_label())
print(available or scan_label())
