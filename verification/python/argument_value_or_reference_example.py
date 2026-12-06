def revise_label(copies, label):
    copies += 1
    label["code"] = "수정"
    label = {"code": "지역"}
    print("%d:%s" % (copies, label["code"]))


copies = 2
label = {"code": "원본"}
revise_label(copies, label)
print("%d:%s" % (copies, label["code"]))
