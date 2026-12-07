type Readings = { ceiling: number; door: string };
type ReadingText<T> = { readonly [K in keyof T]: string };
type WireValue<T> = T extends number ? number[] : string;

var display: ReadingText<Readings> = { ceiling: "21도", door: "닫힘" };
var samples: WireValue<Readings["ceiling"]> = [21, 22];
console.log(display.door + " " + samples.length);

var bad: WireValue<Readings["ceiling"]> = "스물하나";
