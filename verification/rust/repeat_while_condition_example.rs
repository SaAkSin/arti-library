fn main() {
    let mut stock = 3;
    while stock > 0 {
        println!("{}", stock);
        stock = if stock > 1 { stock - 2 } else { 0 };
    }
    println!("남은 수량: {}", stock);
}
