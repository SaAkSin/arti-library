if __name__ == "__main__":
    print("프로그램 시작")


if __name__ == "__main__":
    from contextlib import redirect_stdout
    from importlib import import_module
    from io import StringIO
    from pathlib import Path

    with redirect_stdout(StringIO()) as captured:
        import_module(Path(__file__).stem)
    print("가져오기: " + (captured.getvalue() or "출력 없음"))
