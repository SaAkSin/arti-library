var original = { size: "small", color: "blue" };
var updated = { ...original, size: "large" };

console.log(original.size, updated.size, updated.color);
