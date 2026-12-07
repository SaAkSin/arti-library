declare const __filename: string;

declare module "node:fs" {
    export function openSync(path: string, flags: "r"): number;
    export function closeSync(fd: number): void;
    export function readSync(fd: number, buffer: Uint8Array, offset: number, length: number, position: number | null): number;
}
