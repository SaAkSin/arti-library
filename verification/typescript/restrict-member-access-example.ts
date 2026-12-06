class Locker {
    private contents: number;

    constructor(contents: number) {
        this.contents = contents;
    }

    stock(): number {
        return this.contents;
    }
}

var locker = new Locker(4);
console.log(locker.stock());
