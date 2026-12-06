interface ReceiptLabel {
    label(): string;
}

abstract class StandardLabel implements ReceiptLabel {
    protected abstract location(): string;

    label(): string {
        return "수령: " + this.location();
    }
}

class DeskLabel extends StandardLabel {
    protected location(): string {
        return "창구";
    }
}

class LockerLabel extends StandardLabel {
    protected location(): string {
        return "보관함";
    }

    label(): string {
        return "비대면: " + this.location();
    }
}

var desk: ReceiptLabel = new DeskLabel();
var locker: ReceiptLabel = new LockerLabel();
console.log(desk.label(), locker.label());
