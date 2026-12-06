class Weight {
    grams: number;

    constructor(grams: number) {
        this.grams = grams;
    }
}

console.log(new Weight(250) + new Weight(90));
