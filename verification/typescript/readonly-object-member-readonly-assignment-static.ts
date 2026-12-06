class Parcel {
    readonly bin = { stock: 2 };
}

new Parcel().bin = { stock: 0 };
