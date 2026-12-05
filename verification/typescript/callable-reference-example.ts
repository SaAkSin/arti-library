function lengthOf(text: string): number {
  return text.length;
}

console.log(["a", "bb", "ccc"].map(lengthOf).join(",")); // 1,2,3

console.log(["1", "2", "3"].map(parseInt).join(","));
