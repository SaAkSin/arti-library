function totalCost(price: number, quantity: number, delivery: number): number {
    return price * quantity + delivery;
}

var curried = (price: number) => (quantity: number) => (delivery: number) =>
    totalCost(price, quantity, delivery);
var quantityForFive = curried(5);
console.log(quantityForFive(3)(2), quantityForFive(4)(2));
