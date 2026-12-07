class Reading:
    label = "측정 자료"


source = Reading()
alias = source
del source

print("남은 이름:", alias.label)
del alias
print("직접 이름 삭제")
