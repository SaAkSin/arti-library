def dispatch(problem):
    try:
        raise problem
    except (ValueError, TypeError) as caught:
        print("입력 수정:", caught)

dispatch(ValueError("형식 오류"))
unexpected = RuntimeError("연결 오류")
try:
    dispatch(unexpected)
except RuntimeError as caught:
    print("바깥 처리:", caught is unexpected)
