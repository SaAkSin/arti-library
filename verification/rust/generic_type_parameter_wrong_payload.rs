struct Parcel<T> {
    payload: T,
}

fn wrap<T>(payload: T) -> Parcel<T> {
    Parcel { payload: payload }
}

fn main() {
    println!("{}", wrap::<i32>("열둘").payload + 1);
    println!("{}", wrap("north").payload.to_uppercase());
}
