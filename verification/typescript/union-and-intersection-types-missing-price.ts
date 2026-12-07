type Labelled = { label: string };
type Priced = { cents: number };

function describe(entry: Labelled | Priced): string {
    if ("label" in entry) {
        return entry.label;
    }
    return entry.cents + "센트";
}

function pack(entry: Labelled & Priced): string {
    return entry.label + " " + entry.cents;
}

console.log(describe({ cents: 500 }));
console.log(pack({ label: "원두", cents: 500 }));

pack({ label: "원두" });
