class Locker {
    private contents: number;

    constructor(contents: number) {
        this.contents = contents;
    }
}

console.log(new Locker(4).contents);
