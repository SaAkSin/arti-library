function* listing(): Generator<string, string, unknown> {
    try {
        yield "첫째";
        yield "둘째";
        return "완료";
    } finally {
        console.log("정리");
    }
}

var rows = listing();
console.log(rows.next().value);
var finalStep = rows.return("호출자 종료");
console.log(finalStep.value, finalStep.done);
