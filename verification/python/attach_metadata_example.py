from typing import Annotated, get_type_hints


def sample() -> Annotated[int, "측정 결과"]:
    return 21


plain = get_type_hints(sample)["return"]
marked = get_type_hints(sample, include_extras=True)["return"]
print("기본 타입:", plain.__name__)
print("메타데이터:", marked.__metadata__[0])
print("함수 값:", sample())
