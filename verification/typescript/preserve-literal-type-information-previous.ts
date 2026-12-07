function remember<T extends { mode: string }>(settings: T): T {
    return settings;
}

const settings = remember({ mode: "quiet" } as const);
const fixed: "quiet" = settings.mode;
console.log(fixed);
