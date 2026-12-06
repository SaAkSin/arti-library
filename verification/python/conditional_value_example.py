def label(state):
    print(state)
    return state


available = True
chosen = label("준비") if available else label("대기")
print("[" + chosen + "]")
