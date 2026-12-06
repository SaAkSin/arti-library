class CatalogTag {
    static [Symbol.hasInstance](value: unknown): value is { slot: number } {
        return typeof value === "object" && value !== null && "slot" in value;
    }
}
export function slotOf(value: unknown) {
    return value instanceof CatalogTag ? value.slot : undefined;
}
