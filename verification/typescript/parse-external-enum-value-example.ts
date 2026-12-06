enum ReceiptCode {
    Desk = "desk-v1",
    Locker = "locker-v1",
}

function parseReceiptCode(raw: unknown): ReceiptCode | undefined {
    switch (raw) {
        case ReceiptCode.Desk:
            return ReceiptCode.Desk;
        case ReceiptCode.Locker:
            return ReceiptCode.Locker;
        default:
            return undefined;
    }
}

for (var input of ["desk-v1", "Desk", "unknown", 3]) {
    var code = parseReceiptCode(input);
    console.log(code === undefined ? "알 수 없음" : code);
}
