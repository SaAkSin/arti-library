export function field<T extends { slot: number }>() { const label: `${keyof T & string}:catalog` = "slot:catalog"; }
