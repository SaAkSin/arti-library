/// <reference path="./worker-threads.fixture.d.ts" />

import { isMainThread, parentPort, Worker, workerData } from "node:worker_threads";

function join(worker: Worker): Promise<number> {
    return new Promise((resolve, reject) => {
        let result: unknown;
        worker.on("message", value => { result = value; });
        worker.once("error", reject);
        worker.once("exit", code => {
            if (code === 0 && typeof result === "number") {
                resolve(result);
            } else {
                reject(new Error("작업이 결과 없이 종료됨"));
            }
        });
    });
}

async function main(): Promise<void> {
    const results = await Promise.allSettled([
        join(new Worker(__filename, { workerData: 21 })),
        join(new Worker(__filename, { workerData: -1 })),
    ]);
    for (const result of results) {
        if (result.status === "fulfilled") {
            console.log("반환", result.value);
        } else {
            console.log("실패", result.reason.message);
        }
    }
}

if (isMainThread) {
    void main();
} else {
    const quantity = workerData as number;
    if (quantity < 0) {
        throw new Error("수량 오류");
    }
    parentPort?.postMessage(quantity * 2);
}
