function withReading<T>(use: (read: () => number) => T): T {
    let active = true;
    try {
        return use(() => {
            if (!active) throw new Error("읽기 기간 종료");
            return 21;
        });
    } finally {
        active = false;
    }
}

const later = withReading(read => {
    console.log("범위 안:", read());
    return read;
});

try {
    later();
} catch (error) {
    if (!(error instanceof Error)) throw error;
    console.log(error.message);
}
