function outline(payload: unknown) {
    return typeof payload === "string" ? payload.toUpperCase() : "";
}
