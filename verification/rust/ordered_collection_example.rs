fn main() {
    let steps: [&str; 3] = ["A", "B", "A"];
    println!("{:?} {}", steps, steps[1]);
    println!("{:?}", steps.get(8));
}
