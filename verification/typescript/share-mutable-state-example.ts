/// <reference path="./worker-threads.fixture.d.ts" />

import { isMainThread, parentPort, Worker, workerData } from "node:worker_threads";

type Inputs = { copy: { count: number }; shared: SharedArrayBuffer };

if (isMainThread) {
    const copy = { count: 0 };
    const shared = new SharedArrayBuffer(Int32Array.BYTES_PER_ELEMENT);
    const worker = new Worker(__filename, { workerData: { copy, shared } });
    worker.once("message", childCount => {
        console.log("원래 객체", copy.count);
        console.log("작업 복사본", childCount);
        console.log("공유 버퍼", Atomics.load(new Int32Array(shared), 0));
    });
} else {
    const { copy, shared } = workerData as Inputs;
    copy.count += 1;
    Atomics.store(new Int32Array(shared), 0, 1);
    parentPort?.postMessage(copy.count);
}
