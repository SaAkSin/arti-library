fn main() {
    println!("끝 제외");
    for seat in 2..5 {
        println!("{}", seat);
    }

    println!("끝 포함");
    for seat in 2..=5 {
        println!("{}", seat);
    }
}
