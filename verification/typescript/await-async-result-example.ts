async function collect(source: Promise<number>): Promise<number> {
    console.log("측정 대기");
    return (await source) + 1;
}

async function show(source: Promise<number>): Promise<void> {
    try {
        const reading = await collect(source);
        console.log("수신", reading);
    } catch (error) {
        console.log("측정 실패");
    }
}

async function main(): Promise<void> {
    const result = show(Promise.resolve(21));
    console.log("다른 일");
    await result;
    await show(Promise.reject(new Error("값 없음")));
}

main();
