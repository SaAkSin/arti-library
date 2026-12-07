declare const __filename: string;

declare module "node:worker_threads" {
    export const isMainThread: boolean;
    export const workerData: unknown;
    export const parentPort: MessagePort | null;
    export class MessagePort {
        postMessage(value: unknown): void;
        on(event: "message", callback: (value: any) => void): this;
        once(event: "message", callback: (value: any) => void): this;
        once(event: "close", callback: () => void): this;
        close(): void;
    }
    export class MessageChannel {
        readonly port1: MessagePort;
        readonly port2: MessagePort;
    }
    export class Worker {
        constructor(filename: string, options?: {workerData?: unknown; transferList?: MessagePort[]});
        postMessage(value: unknown): void;
        on(event: "message", callback: (value: any) => void): this;
        once(event: "message", callback: (value: any) => void): this;
        once(event: "error", callback: (error: Error) => void): this;
        once(event: "exit", callback: (code: number) => void): this;
    }
}
