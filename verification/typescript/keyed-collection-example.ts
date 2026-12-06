const routes = new Map<string | number, string | null>();
routes.set("pending", null);
routes.set(7, "number");
routes.set("7", "string");
routes.set(7, "updated");

console.log(routes.get(7), routes.get("7"));
console.log(routes.has("pending"), routes.get("pending"));
console.log(routes.has("unknown"), routes.get("unknown"));
console.log(Array.from(routes.keys(), key => typeof key).join(","));
