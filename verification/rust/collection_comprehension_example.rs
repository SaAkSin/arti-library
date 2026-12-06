fn main() {
    let counts = [3, 8, 5, 12];
    let selected: Vec<i32> = counts
        .iter()
        .copied()
        .filter(|count| *count >= 8)
        .map(|count| count * 2)
        .collect();
    println!("{:?} {:?}", selected, counts);
    let empty: Vec<i32> = counts.iter().copied().filter(|count| *count > 20).collect();
    println!("{:?}", empty);
}
