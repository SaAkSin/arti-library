interface ReceiptLabel {
    label(): string;
}

class NumericTag {
    label(): number {
        return 42;
    }
}

function displayTag(tag: ReceiptLabel): string {
    return tag.label();
}

displayTag(new NumericTag());
