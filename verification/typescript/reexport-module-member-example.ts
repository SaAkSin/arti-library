// public_api.ts는 export { label as parcelLabel } from "./labels";로 공개 경로를 만듭니다.
import { parcelLabel } from "./module-parts/public_api";

console.log(parcelLabel("a-7"));
