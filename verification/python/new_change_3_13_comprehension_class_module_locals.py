module_stamp = "공개"

class Shelf:
    class_stamp = "분류"
    flags = ["class_stamp" in locals() for entry in (1,)]

print(["module_stamp" in locals() for entry in (1,)], Shelf.flags)
