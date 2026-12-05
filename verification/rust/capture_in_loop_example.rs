fn main() {
    let mut printers: Vec<Box<dyn Fn() -> i32>> = Vec::new();
    for n in 1..=3 {
        printers.push(Box::new(move || n));
    }
    let values: Vec<i32> = printers.iter().map(|p| p()).collect();
    println!("{:?}", values); // [1, 2, 3]
}
