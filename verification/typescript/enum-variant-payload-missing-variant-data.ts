type Receipt =
    { kind: "desk"; counter: number } |
    { kind: "locker"; pin: string };

function show(receipt: Receipt): void {
    console.log(receipt.kind);
}

show({ kind: "locker" });
