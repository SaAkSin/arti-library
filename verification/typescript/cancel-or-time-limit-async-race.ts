async function main(): Promise<void> {
    let release: (value: string) => void = () => { throw new Error("준비되지 않음"); };
    const pending = new Promise<string>(resolve => { release = resolve; });

    console.log(await Promise.race([pending, Promise.resolve("기다리기 중단")]));
    release("작업은 완료");
    console.log(await pending);
}

main();
