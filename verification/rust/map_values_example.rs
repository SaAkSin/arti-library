fn main() {
    let weights = [2, 4, 1];
    let grams: Vec<_> = weights.iter().map(|kg| kg * 1000).collect();

    println!("{:?}", grams);
}
