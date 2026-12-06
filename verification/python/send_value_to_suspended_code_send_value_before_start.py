def receipt_total():
    count = yield "수량?"
    yield count * 3


receipt_total().send(4)
