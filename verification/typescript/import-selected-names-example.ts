import { label } from "./module-parts/labels";
import type { EntryShape } from "./module-parts/entry_shape";

const entry: EntryShape = { id: 7 };
console.log(label("a-" + entry.id));
