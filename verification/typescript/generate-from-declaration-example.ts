const manifest = { north: 21, south: 23 };

function readers(values: Record<string, number>): Map<string, () => number> {
    const result = new Map<string, () => number>();
    for (const key of Object.keys(values)) {
        result.set(key, () => values[key]);
    }
    return result;
}

const read = readers(manifest);
console.log("생성:", [...read.keys()].join(" "));
manifest.north = 25;
console.log("조회:", read.get("north")!(), read.get("south")!());
