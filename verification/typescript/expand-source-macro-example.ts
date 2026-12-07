const entries = [["north", 21], ["south", 23]] as const;
const declarations = entries.map(([name, value]) =>
    `export const ${name} = ${JSON.stringify(value)};`,
);

console.log("생성한 선언:", declarations.length);
console.log(declarations.join("\n"));
