def make_counter():
    count = 0

    def increment():
        count += 1
        return count

    return increment


make_counter()()
