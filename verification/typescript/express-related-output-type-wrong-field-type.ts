interface Inventory { shelf: string; stock: number }

function readField<T, K extends keyof T>(source: T, field: K): T[K] {
    return source[field];
}

var inventory: Inventory = { shelf: "B", stock: 18 };
console.log(readField(inventory, "stock") + 2);
console.log(readField(inventory, "shelf").toLowerCase());

var invalid: number = readField(inventory, "shelf");
