from typing import Union

print(type(Union[bytes, int]) is type(bytes | int), repr(Union[bytes, int]))
