def compose(first, second):
    def apply(value):
        return second(first(value))
    return apply


def normalize_label(text):
    return text.strip().lower()


def wrap_label(text):
    return "[" + text + "]"


make_label = compose(normalize_label, wrap_label)
print(make_label("  NAVY  "), make_label(" RUST "))
