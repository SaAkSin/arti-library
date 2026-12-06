def seen():
    marker = "카탈로그"
    return ["marker" in locals() for item in (0,)][0]

print(seen())
