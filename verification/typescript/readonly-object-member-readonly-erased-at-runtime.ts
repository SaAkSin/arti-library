class Parcel {
    readonly bin: { stock: number };

    constructor(bin: { stock: number }) {
        this.bin = bin;
    }
}

var parcel = new Parcel({ stock: 2 });
console.log(Reflect.set(parcel, "bin", { stock: 7 }), parcel.bin.stock);
