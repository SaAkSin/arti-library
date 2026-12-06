function compareStock(value: number | string, expected: number | string) {
  console.log(value == expected, value === expected);
}

compareStock(6, "6");
