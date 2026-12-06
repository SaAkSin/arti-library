for expression in ("assert (__debug__ := 1)", "assert await 1"):
    try:
        compile(expression, "<check>", "exec", optimize=1)
    except SyntaxError:
        print("구문 오류")
    else:
        print("검사 생략")
