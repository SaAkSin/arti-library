import { start } from "./direct-execution-guard-example";

if (typeof start === "function") {
    console.log("가져오기 완료");
}
