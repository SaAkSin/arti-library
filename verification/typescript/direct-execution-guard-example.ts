declare const require: { main: unknown };
declare const module: unknown;

export function start(): void {
    console.log("프로그램 시작");
}

if (require.main === module) {
    start();
}
