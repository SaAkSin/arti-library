struct PairFrame([u8; 2]);

fn main() {
    let frame = PairFrame([8, 9]);
    println!("{}", frame.0.len());
}
