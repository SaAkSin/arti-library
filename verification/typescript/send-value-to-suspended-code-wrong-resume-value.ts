function* readCount(): Generator<string, void, number> {
    var count = yield "수량?";
    console.log(count);
}

var receipt = readCount();
receipt.next();
receipt.next("4");
