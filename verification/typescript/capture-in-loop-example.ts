const printers: Array<() => number> = [];
for (let n = 1; n <= 3; n++) {
  printers.push(() => n);
}
console.log(printers.map((p) => p()).join(",")); // 1,2,3
