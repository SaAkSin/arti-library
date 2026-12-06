declare function register<Key extends string>(known: Key[], selected: NoInfer<Key>): Key;
const board: "west" = register(["west"], "west");
