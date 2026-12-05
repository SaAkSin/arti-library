for value in [0, False]:
    match value:
        case False:
            print(f"{value!r}: False와 같은 객체")
        case 0:
            print(f"{value!r}: 0과 같은 값")
