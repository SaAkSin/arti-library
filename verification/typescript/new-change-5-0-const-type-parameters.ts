function selected<const Items extends readonly string[]>(items: Items): Items { return items; }
const exact: readonly ["초안", "완료"] = selected(["초안", "완료"]);
