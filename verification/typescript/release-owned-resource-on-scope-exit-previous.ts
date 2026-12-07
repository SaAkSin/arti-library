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

const fd = openSync(__filename, "r");
try {
    console.log("읽기:", readSync(fd, new Uint8Array(1), 0, 1, null));
} finally {
    closeSync(fd);
    console.log("반납");
}
assertClosed(fd);
