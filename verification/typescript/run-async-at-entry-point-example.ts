async function main(): Promise<number> {
    try {
        console.log("작업 시작");
        return await Promise.resolve(21);
    } finally {
        console.log("정리");
    }
}

console.log("진입");
main().then(value => console.log("완료", value)).catch(error => console.error(error));
console.log("호출 반환");
