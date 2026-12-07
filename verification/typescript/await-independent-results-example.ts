async function main(): Promise<void> {
    const stored = await Promise.all([Promise.resolve("북쪽"), Promise.resolve("남쪽")]);
    console.log(stored.join(" "));

    let release: () => void = () => { throw new Error("준비되지 않음"); };
    const gate = new Promise<void>(resolve => { release = resolve; });

    async function north(): Promise<string> {
        console.log("북쪽 대기");
        await gate;
        console.log("북쪽 완료");
        return "북쪽 자료";
    }

    async function south(): Promise<string> {
        console.log("남쪽 시작");
        throw new Error("남쪽 실패");
    }

    const remaining = north();
    try {
        await Promise.all([remaining, south()]);
    } catch (error) {
        console.log("모으기 실패");
    }

    release();
    console.log(await remaining);
}

main();
