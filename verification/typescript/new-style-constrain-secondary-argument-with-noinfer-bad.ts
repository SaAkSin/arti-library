declare function register<Key extends string>(known: Key[], selected: Key): Key;
const board: "west" = register(["west"], "east");
