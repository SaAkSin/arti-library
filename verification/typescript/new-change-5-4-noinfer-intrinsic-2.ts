declare function reserve<Key extends string>(keys: Key[], chosen: NoInfer<Key>): Key;
reserve(["A1"], "B2");
