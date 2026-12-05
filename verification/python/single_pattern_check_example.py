for response in [{"status": "ok", "data": 42}, {"status": "error"}]:
    match response:
        case {"status": "ok", "data": data}:
            print(f"받은 값 {data}")
        case _:
            print("실패")
