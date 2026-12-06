function sumRowsTail(left: number, total: number): number {
    if (left <= 0) {
        return total;
    }
    return sumRowsTail(left - 1, total + left);
}

function sumRowsLoop(left: number, total: number): number {
    while (left > 0) {
        total += left;
        left -= 1;
    }
    return total;
}

console.log(sumRowsTail(0, 3), sumRowsTail(4, 3), sumRowsLoop(4, 3));
