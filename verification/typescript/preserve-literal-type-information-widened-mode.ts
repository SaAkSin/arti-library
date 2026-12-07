function remember<const T extends { mode: string }>(settings: T): T {
    return settings;
}

const direct = remember({ mode: "quiet" });
const fixed: "quiet" = direct.mode;
const stored = { mode: "quiet" };
const wide: string = remember(stored).mode;
console.log(fixed + " " + wide);

const invalid: "quiet" = remember(stored).mode;
