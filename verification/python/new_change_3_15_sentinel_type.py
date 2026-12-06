import copy

NOT_SPECIFIED = sentinel("NOT_SPECIFIED")
print(repr(NOT_SPECIFIED), copy.copy(NOT_SPECIFIED) is NOT_SPECIFIED)
print(NOT_SPECIFIED | str)
