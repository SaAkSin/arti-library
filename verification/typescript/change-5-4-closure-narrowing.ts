function format(input: string | number): () => string {
  let value = input;
  if (typeof value === "number") {
    value = value.toFixed(2);
  }
  return () => value.toUpperCase();
}

console.log(format(1.5)());
