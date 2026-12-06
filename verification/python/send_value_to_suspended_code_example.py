def receipt_total():
    count = yield "수량?"
    yield "합계=%d" % (count * 3)


receipt = receipt_total()
print(receipt.send(None))
print(receipt.send(4))
print(next(receipt, "끝"))
