function shippingWeight<T extends { weight: number }>(item: T): number {
    return item.weight;
}

console.log(shippingWeight({ weight: 4, bin: "북쪽" }));

shippingWeight({});
