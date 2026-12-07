// package.json은 이름과 두 공개 경로를 정의합니다.
import { label } from "@arti-example/parcel-labels";
import { packageCount } from "@arti-example/parcel-labels/counts";

console.log(label("A-7"), packageCount());
