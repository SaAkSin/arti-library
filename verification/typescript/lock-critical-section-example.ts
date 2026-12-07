/// <reference path="./worker-threads.fixture.d.ts" />

import { isMainThread, Worker, workerData } from "node:worker_threads";

type Packet = { shared: SharedArrayBuffer; quantity: number };

function lockAndAccept(data: Int32Array, quantity: number): void {
    while (Atomics.compareExchange(data, 0, 0, 1) !== 0) {
        Atomics.wait(data, 0, 1);
    }
    try {
        data[1] += 1;
        data[2] += quantity;
    } finally {
        Atomics.store(data, 0, 0);
        Atomics.notify(data, 0, 1);
    }
}

function waitForExit(worker: Worker): Promise<void> {
    return new Promise((resolve, reject) => {
        worker.once("error", reject);
        worker.once("exit", code => {
            if (code === 0) resolve();
            else reject(new Error("작업 스레드 실패"));
        });
    });
}

async function main(): Promise<void> {
    const shared = new SharedArrayBuffer(3 * Int32Array.BYTES_PER_ELEMENT);
    await Promise.all([2, 3].map(quantity =>
        waitForExit(new Worker(__filename, { workerData: { shared, quantity } })),
    ));
    const data = new Int32Array(shared);
    console.log("접수", Atomics.load(data, 1));
    console.log("합계", Atomics.load(data, 2));
}

if (isMainThread) {
    void main();
} else {
    const { shared, quantity } = workerData as Packet;
    const data = new Int32Array(shared);
    for (let index = 0; index < 20; index++) {
        lockAndAccept(data, quantity);
    }
}
