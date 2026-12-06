interface ReceiptLabel {
    label(): string;
}

class CounterTag {
    label(): string {
        return "창구";
    }
}

function displayTag(tag: ReceiptLabel): string {
    return "[" + tag.label() + "]";
}

console.log(displayTag(new CounterTag()));
