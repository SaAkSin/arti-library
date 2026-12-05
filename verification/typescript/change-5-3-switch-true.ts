function describe(value: string | number): string {
  switch (true) {
    case typeof value === "string":
      return value.toUpperCase();
    case typeof value === "number":
      return value.toFixed(1);
    default:
      return "other";
  }
}

console.log(describe("a"), describe(2));
