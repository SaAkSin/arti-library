fn main() {
    let mut printers: Vec<Box<dyn Fn() -> i32>> = Vec::new();
    for n in 1..=3 {
        printers.push(Box::new(|| n));
    }
    println!("{}", printers.len());
}
