function untilAbort(signal: AbortSignal): Promise<void> {
    return new Promise((resolve, reject) => {
        const stop = () => reject(new Error("요청 취소"));
        if (signal.aborted) {
            stop();
        } else {
            signal.addEventListener("abort", stop, { once: true });
        }
    });
}

async function waitForReading(signal: AbortSignal): Promise<void> {
    try {
        console.log("대기");
        await untilAbort(signal);
    } finally {
        console.log("정리");
    }
}

async function main(): Promise<void> {
    const controller = new AbortController();
    const reading = waitForReading(controller.signal);
    console.log("취소 요청");
    controller.abort();

    try {
        await reading;
    } catch (error) {
        console.log("취소 확인");
    }
}

main();
