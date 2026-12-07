const source = new ArrayBuffer(2);
const original = new Uint8Array(source);
original.set([21, 23]);

const destination = structuredClone(source, { transfer: [source] });

console.log("대상:", Array.from(new Uint8Array(destination)).join(" "));
console.log("원래 버퍼의 길이:", source.byteLength);
console.log("원래 뷰의 길이:", original.length);
try {
    new Uint8Array(source);
} catch (error) {
    if (!(error instanceof TypeError)) throw error;
    console.log("원래 버퍼 사용 거부");
}
