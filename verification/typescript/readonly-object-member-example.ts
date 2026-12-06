class Parcel {
    readonly bin: { stock: number };

    constructor(bin: { stock: number }) {
        this.bin = bin;
    }
}

var parcel = new Parcel({ stock: 2 });
parcel.bin.stock += 1;
console.log(parcel.bin.stock);
