type HasCode<T> = T extends { code: number } ? 1 : 0;
export function route<T extends object>(input: HasCode<T>) { const lane: 0 = input; }
