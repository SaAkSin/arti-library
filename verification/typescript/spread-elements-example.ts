const first = ["A", "B"];
const next = [...first, ...["A"]];
const baseSettings = { mode: "draft", limit: 3 };
const overrideSettings = { mode: "ready" };
const combinedSettings = { ...baseSettings, ...overrideSettings };

console.log(next.join(","));
console.log(combinedSettings.mode, combinedSettings.limit, baseSettings.mode);
