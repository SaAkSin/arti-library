from functools import partial


def badge_line(prefix, name, ending):
    return prefix + name + ending


book = partial(badge_line, "책: ")
print(book("지도", "."), book("수첩", "!"))
