function* receiptTotal(): Generator<string, string, number> {
    var count = yield "수량?";
    var extra = yield "합계=" + (count * 3);
    return "추가=" + extra;
}

var receipt = receiptTotal();
var firstStep = receipt.next(99);
var total = receipt.next(4);
var end = receipt.next(2);
console.log(firstStep.value, firstStep.done);
console.log(total.value, total.done);
console.log(end.value, end.done);
