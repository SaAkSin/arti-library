for n in [-3, 0, 4, 7]:
    match n:
        case 0:
            label = "영"
        case x if x < 0:
            label = "음수"
        case x if x % 2 == 0:
            label = "양의 짝수"
        case _:
            label = "양의 홀수"
    print(label)
