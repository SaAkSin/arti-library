/// <reference path="./worker-threads.fixture.d.ts" />

import { isMainThread, MessageChannel, type MessagePort, Worker, workerData } from "node:worker_threads";

if (isMainThread) {
    const { port1, port2 } = new MessageChannel();
    const seen: number[] = [];
    port1.on("message", value => seen.push(value));
    port1.once("close", () => {
        console.log("접수", seen.length);
        console.log("합계", seen.reduce((sum, quantity) => sum + quantity, 0));
    });
    new Worker(__filename, { workerData: port2, transferList: [port2] });
} else {
    const port = workerData as MessagePort;
    port.postMessage(2);
    port.postMessage(3);
    port.close();
}
