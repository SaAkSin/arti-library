function convert(): string { throw new Error("형식 불일치"); }
async function store(record = convert()) { return record; }
try {
    void store().catch(() => console.log("비동기 거부"));
} catch {
    console.log("동기 예외");
}
