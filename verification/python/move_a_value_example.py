slots = {"현재": {"label": "북쪽"}}
alias = slots["현재"]
destination = slots.pop("현재")

print("대상:", destination["label"])
print("원래 자리 비움:", "현재" not in slots)
print("별칭으로 접근 가능:", alias is destination)
