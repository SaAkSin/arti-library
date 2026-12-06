try:
    with object():
        pass
except (TypeError, AttributeError) as exc:
    print(type(exc).__name__)
