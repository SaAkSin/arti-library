class Tagged:
    def tag(self):
        return "[" + self.code() + "]"

    def file_label(self):
        return "보관 " + self.tag()


class Desk:
    def code(self):
        return "D4"


class Locker:
    def code(self):
        return "L7"


class TaggedDesk(Tagged, Desk):
    pass


class TaggedLocker(Tagged, Locker):
    pass


print(TaggedDesk().file_label() + " " + TaggedLocker().file_label())
