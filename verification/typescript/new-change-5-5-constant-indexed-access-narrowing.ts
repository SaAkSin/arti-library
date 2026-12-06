export function titleOf(row: Record<string, unknown>, key: string) {
    if (typeof row[key] === "string") return row[key].toUpperCase();
}
