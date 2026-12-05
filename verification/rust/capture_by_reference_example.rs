fn main() {
    let mut count = 0;
    let mut increment = || count += 1;
    increment();
    increment();
    println!("{}", count); // 2
}
