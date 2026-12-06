class Weight {
    grams: number;

    constructor(grams: number) {
        this.grams = grams;
    }

    plus(other: Weight): Weight {
        return new Weight(this.grams + other.grams);
    }
}

var left = new Weight(250);
var right = new Weight(90);
console.log(left.plus(right).grams, left.grams);
