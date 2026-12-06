class Locker:
    def __init__(self, contents):
        self.__contents = contents

    def stock(self):
        return self.__contents


locker = Locker(4)
print(locker.stock())
try:
    print(locker.__contents)
except AttributeError:
    print("원래 이름으로 읽기 불가")
print(locker._Locker__contents)
