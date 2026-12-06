interface ReceiptLabel {
    label(): string;
}

class DeskLabel {
    label(): string {
        return "창구";
    }
}

class LockerLabel {
    label(): string {
        return "보관함";
    }
}

function displayTag(tag: ReceiptLabel): string {
    return "[" + tag.label() + "]";
}

console.log(displayTag(new DeskLabel()) + displayTag(new LockerLabel()));
