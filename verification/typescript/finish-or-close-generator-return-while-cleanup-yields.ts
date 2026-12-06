function* listing(): Generator<string, string, unknown> {
    try {
        yield "첫째";
        return "완료";
    } finally {
        yield "정리 중";
    }
}

var rows = listing();
console.log(rows.next().value);
var closing = rows.return("중단");
console.log(closing.value, closing.done);
var finalStep = rows.next();
console.log(finalStep.value, finalStep.done);
