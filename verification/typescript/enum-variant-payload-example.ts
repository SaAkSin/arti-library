type Receipt =
    { kind: "desk"; counter: number } |
    { kind: "locker"; pin: string };

function describe(receipt: Receipt): string {
    switch (receipt.kind) {
        case "desk":
            return "창구 " + receipt.counter;
        case "locker":
            return "보관함 " + receipt.pin;
    }
}

console.log(describe({ kind: "desk", counter: 4 }), describe({ kind: "locker", pin: "L7" }));
