const order = {copies: 7, size: "A4"};
let copies: number;
let paperSize: string;
({copies, size: paperSize} = order);
console.log(copies, paperSize);
