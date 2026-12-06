"use strict";

function countRowsTail(left: number, total: number): number {
    if (left <= 0) {
        return total;
    }
    return countRowsTail(left - 1, total + 1);
}

try {
    countRowsTail(1000000, 0);
    console.log("완료");
} catch (error) {
    if (!(error instanceof RangeError)) {
        throw error;
    }
    console.log("스택 한도");
}
