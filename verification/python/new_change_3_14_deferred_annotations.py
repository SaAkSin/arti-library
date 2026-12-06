def seal(record: Envelope) -> Envelope:
    return record

class Envelope:
    pass

annotation = seal.__annotations__["record"]
print(annotation.__name__, hasattr(seal, "__annotate__"))
