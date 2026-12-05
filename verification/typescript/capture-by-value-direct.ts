let rate = 10;
const withTax = (price: number): number => price + (price * rate) / 100;
rate = 20;
console.log(withTax(1000));
