class ShelfTag {
    private label: string;

    constructor(label: string) {
        this.label = label;
    }

    toString(): string {
        return "[" + this.label + "]";
    }
}

var tag = new ShelfTag("저온");
console.log(String(tag));
