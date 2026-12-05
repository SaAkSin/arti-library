function makeWithTax(rate: number) {
  return (price: number): number => price + (price * rate) / 100;
}

let rate = 10;
const withTax = makeWithTax(rate);
rate = 20;
console.log(withTax(1000)); // 1100
