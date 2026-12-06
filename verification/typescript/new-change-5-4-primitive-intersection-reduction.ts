declare function join<T, U>(item: T, lane: U): T & U;
export function expand<T extends "front" | "back">(position: T, offset: number) {
    return join(position, offset);
}
