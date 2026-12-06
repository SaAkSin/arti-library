import type { Vault } from "./drawer.js" with { "resolution-mode": "require" };
type Registered = import("./drawer.js", { with: { "resolution-mode": "require" } }).Vault;
const picked: Vault = {} as Registered;
