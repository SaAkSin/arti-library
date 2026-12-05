function multiplier(factor: number): (x: number) => number {
  return (x) => x * factor;
}

const triple = multiplier(3);
console.log(triple(5)); // 15
