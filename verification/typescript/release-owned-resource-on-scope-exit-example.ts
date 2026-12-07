/// <reference path="./file-lease.fixture.d.ts" />

import { closeSync, openSync, readSync } from "node:fs";

function assertClosed(fd: number): void {
    try {
        readSync(fd, new Uint8Array(1), 0, 1, null);
    } catch (error) {
        if (error instanceof Error && "code" in error && error.code === "EBADF") {
            console.log("닫힘 확인");
            return;
        }
        throw error;
    }
    throw new Error("파일이 아직 열려 있습니다.");
}

class FileLease {
    constructor(readonly fd: number) {}
    [Symbol.dispose](): void {
        closeSync(this.fd);
        console.log("반납");
    }
}

function inspect(fail: boolean): void {
    const fd = openSync(__filename, "r");
    try {
        using file = new FileLease(fd);
        console.log("읽기:", readSync(file.fd, new Uint8Array(1), 0, 1, null));
        if (fail) throw new Error("작업 실패");
    } catch (error) {
        if (!(error instanceof Error) || error.message !== "작업 실패") throw error;
        console.log(error.message);
    }
    assertClosed(fd);
}

inspect(false);
inspect(true);
