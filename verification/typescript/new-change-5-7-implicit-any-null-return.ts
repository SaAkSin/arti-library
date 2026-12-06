declare function cached<T>(create: () => T): T;
const optional = cached(() => null);
