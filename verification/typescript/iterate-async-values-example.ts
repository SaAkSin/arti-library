async function* readings(start: Promise<number>): AsyncIterableIterator<number> {
    const first = await start;
    yield first;
    yield await Promise.resolve(first + 2);
}

async function main(): Promise<void> {
    for await (const value of readings(Promise.resolve(21))) {
        console.log("수신", value);
    }
    console.log("종료");
}

main();
