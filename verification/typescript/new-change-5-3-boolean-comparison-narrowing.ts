export function label(value: string | number) {
    if ((typeof value === "string") === true) return value.toUpperCase();
    return value.toFixed(0);
}
