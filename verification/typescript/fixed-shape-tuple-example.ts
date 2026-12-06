var reading: readonly [string, number] = ["north", 5];
console.log(reading[0], reading[1], reading.length);
console.log(Array.isArray(reading), Object.isFrozen(reading));
