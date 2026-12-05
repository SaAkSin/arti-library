const printers: Array<() => number> = [];
for (var n = 1; n <= 3; n++) {
  printers.push(() => n);
}
console.log(printers.map((p) => p()).join(","));
