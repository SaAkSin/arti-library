function* labels() {
    var slot = 4;
    yield "D" + slot;
    slot += 3;
    yield "D" + slot;
}

var rows = labels();
var first = rows.next();
var second = rows.next();
console.log(first.value, first.done);
console.log(second.value, second.done);
console.log(rows.next().done);
