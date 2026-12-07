/// <reference path="./worker-threads.fixture.d.ts" />

import { isMainThread, parentPort, Worker } from "node:worker_threads";

function receive(worker: Worker): Promise<string> {
    return new Promise(resolve => worker.once("message", resolve));
}

async function startWorkers(): Promise<void> {
    const workers = [new Worker(__filename), new Worker(__filename)];
    const ready = await Promise.all(workers.map(receive));
    console.log("준비", ready.filter(message => message === "준비").length);

    const finished = workers.map(receive);
    for (const worker of workers) {
        worker.postMessage("시작");
    }
    const results = await Promise.all(finished);
    console.log("완료", results.filter(message => message === "완료").length);
}

if (isMainThread) {
    void startWorkers();
} else if (parentPort) {
    const parent = parentPort;
    parent.once("message", () => parent.postMessage("완료"));
    parent.postMessage("준비");
}
