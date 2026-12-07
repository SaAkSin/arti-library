trait ToWire {
    type Wire;
}

impl ToWire for u16 {
    type Wire = [u8; 2];
}

impl ToWire for bool {
    type Wire = u8;
}

type WireFor<T> = <T as ToWire>::Wire;

fn main() {
    let bytes: WireFor<u16> = [8, 9];
    let flag: WireFor<bool> = [1];
    println!("{} {}", bytes.len(), flag);
}
