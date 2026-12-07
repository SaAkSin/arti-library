async function main(): Promise<void> {
    console.log("진입");
    await new Promise<void>(() => {});
    console.log("완료");
}

main().catch(error => console.error(error));
