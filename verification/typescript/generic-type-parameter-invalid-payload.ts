interface Parcel<T> { payload: T }

function wrap<T>(value: T): Parcel<T> {
    return { payload: value };
}

console.log(wrap(12).payload + 1);
console.log(wrap("동쪽").payload + " 창고");

wrap<number>("열둘");
