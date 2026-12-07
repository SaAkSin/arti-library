/// <reference path="./worker-threads.fixture.d.ts" />

import { isMainThread, parentPort, Worker, workerData } from "node:worker_threads";

function receive(worker: Worker): Promise<number[]> {
    return new Promise((resolve, reject) => {
        let previous: number[] = [];
        worker.on("message", values => { previous = values; });
        worker.once("error", reject);
        worker.once("exit", code => {
            if (code === 0) resolve(previous);
            else reject(new Error("작업 스레드 실패"));
        });
    });
}

async function main(): Promise<void> {
    const shared = new SharedArrayBuffer(Int32Array.BYTES_PER_ELEMENT);
    const parts = await Promise.all([0, 1].map(() =>
        receive(new Worker(__filename, { workerData: shared })),
    ));
    const previous = parts.flat().sort((left, right) => left - right);
    if (previous.length !== 40 || previous.some((value, index) => value !== index)) {
        throw new Error("중복 또는 누락된 순번");
    }
    console.log("접수", previous.length);
    console.log("최종 값", Atomics.load(new Int32Array(shared), 0));
}

if (isMainThread) {
    void main();
} else {
    const total = new Int32Array(workerData as SharedArrayBuffer);
    const previous = Array.from({ length: 20 }, () => Atomics.add(total, 0, 1));
    parentPort?.postMessage(previous);
}
