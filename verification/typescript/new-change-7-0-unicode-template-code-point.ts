type First<S extends string> = S extends `${infer Head}${string}` ? Head : never;
const symbol: First<"📚기록"> = "📚";
