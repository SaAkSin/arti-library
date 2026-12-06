function continuePresent<A, B>(value: A | undefined, next: (input: A) => B | undefined): B | undefined {
    return value === undefined ? undefined : next(value);
}

function reserve(count: number): number | undefined {
    return count < 0 ? undefined : count;
}

var labels = 0;
function describe(count: number): string {
    labels += 1;
    return "칸 " + count;
}

console.log(continuePresent(continuePresent(0, reserve), describe), labels);
console.log(continuePresent(continuePresent(-1, reserve), describe), labels);
console.log(continuePresent(continuePresent(undefined, reserve), describe), labels);
