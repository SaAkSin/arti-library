function readFiniteNumber(rawValue: string): number | undefined {
  if (rawValue.trim() === "") {
    return undefined;
  }
  var numericValue = Number(rawValue);
  return Number.isFinite(numericValue) ? numericValue : undefined;
}

console.log(readFiniteNumber("42"), readFiniteNumber("0"));
console.log(readFiniteNumber("broken"), readFiniteNumber("  "));
console.log(String(42));
