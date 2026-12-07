import inspect


def sample(room: str, *, limit: int = 2) -> int:
    return limit


signature = inspect.signature(sample)
print("이름:", sample.__name__)
print("매개변수:", " ".join(signature.parameters))
print("기본값:", signature.parameters["limit"].default)
print("반환:", signature.return_annotation.__name__)
