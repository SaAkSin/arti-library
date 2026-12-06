import warnings

def reply():
    return None

with warnings.catch_warnings(record=True) as captured:
    warnings.simplefilter("always")
    try:
        reply.__code__.co_lnotab
    except AttributeError:
        print("대체 필요")
    else:
        print("대체 필요" if any(w.category is DeprecationWarning for w in captured) else "이전")
