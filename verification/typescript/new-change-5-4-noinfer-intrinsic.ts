declare function reserve<Key extends string>(keys: Key[], chosen: NoInfer<Key>): Key;
const seat: "A1" = reserve(["A1"], "A1");
