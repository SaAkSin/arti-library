for code in [200, 201, 404, 500]:
    match code:
        case 200 | 201:
            label = "ok"
        case 404:
            label = "missing"
        case _:
            label = "other"
    print(label)
