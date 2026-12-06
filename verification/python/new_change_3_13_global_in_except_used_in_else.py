published = 0

def confirm():
    try:
        pass
    except LookupError:
        global published
    else:
        published = 9

confirm()
print(published)
