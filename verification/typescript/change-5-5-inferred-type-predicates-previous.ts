const values = [1, undefined, 3].filter((v): v is number => v !== undefined);
const total: number = values.reduce((sum, v) => sum + v, 0);
console.log(total);
