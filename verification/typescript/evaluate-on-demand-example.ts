function* generatedLabels(desks: number[], visit: () => void) {
    for (var i = 0; i < desks.length; i++) {
        visit();
        yield "D" + desks[i];
    }
}

var calls = 0;
var labels = generatedLabels([4, 6, 8], () => { calls += 1; });
console.log(calls);
console.log(labels.next().value, calls);
console.log(labels.next().value, calls);
