fn main() {
    let stock = [4, 0, 3];
    let available: Vec<_> = stock.iter().copied().filter(|count| *count > 0).collect();

    println!("{:?}", available);
}
