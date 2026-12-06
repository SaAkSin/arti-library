function countCrates(remaining: number): number {
    if (remaining <= 0) {
        return 0;
    }
    return 1 + countCrates(remaining - 1);
}

console.log(countCrates(0), countCrates(4));
