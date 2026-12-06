function* deskSlots() {
    yield "D4";
    yield "D7";
    return 2;
}

function* shipmentSlots() {
    var count = yield* deskSlots();
    yield "창구 수=" + count;
    return "목록 완료";
}

var slots = shipmentSlots();
console.log(slots.next().value);
console.log(slots.next().value);
console.log(slots.next().value);
var end = slots.next();
console.log(end.value, end.done);
