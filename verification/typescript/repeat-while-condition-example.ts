let stock = 3;
while (stock > 0) {
  console.log(stock);
  stock = stock > 1 ? stock - 2 : 0;
}
console.log("남은 수량: " + stock);
