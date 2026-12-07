# -*- coding: utf-8 -*-
from functools import wraps


def record(function):
    @wraps(function)
    def wrapped(value):
        print("기록 시작")
        result = function(value)
        print("기록 종료")
        return result

    return wrapped


@record
def sample(value):
    return value * 2


print(sample(21))
print(sample.__name__)
