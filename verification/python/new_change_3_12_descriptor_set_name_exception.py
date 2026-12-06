class Field:
    def __set_name__(self, owner, name):
        raise ValueError("사용할 수 없는 필드")

try:
    class Record:
        topic = Field()
except (ValueError, RuntimeError) as exc:
    print(type(exc).__name__, hasattr(exc, "__notes__"))
