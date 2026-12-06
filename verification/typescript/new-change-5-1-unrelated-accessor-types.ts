class Latch {
    get state(): boolean { return true; }
    set state(value: "open" | "close") {}
}
const latch = new Latch();
latch.state = "close";
const wasOpen: boolean = latch.state;
