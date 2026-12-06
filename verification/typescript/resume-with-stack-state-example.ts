function* readArea(prefix: string): Generator<string, string, string> {
    var area = "B";
    var slot = yield prefix + area;
    return prefix + area + slot;
}

function* labelFlow(): Generator<string, string, string> {
    var prefix = "D";
    var label = yield* readArea(prefix);
    return label + ":완료";
}

var flow = labelFlow();
var paused = flow.next();
var ended = flow.next("7");
console.log(paused.value, paused.done);
console.log(ended.value, ended.done);
