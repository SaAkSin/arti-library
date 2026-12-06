const codes = new Set([7, 7, NaN, NaN, 8]);
console.log(codes.size, codes.has(NaN), codes.has(9));
console.log(Array.from(codes).join(","));
