const text = "A한😀e\u0301";
const bytes = new TextEncoder().encode(text).length;
const points = Array.from(text).length;
const clusters = Array.from(new Intl.Segmenter("ko", { granularity: "grapheme" }).segment(text)).length;

console.log(bytes, text.length, points, clusters);
console.log(text.charCodeAt(2).toString(16), text.charCodeAt(3).toString(16));
