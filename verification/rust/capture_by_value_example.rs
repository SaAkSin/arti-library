fn main() {
    let mut rate = 10;
    let with_tax = move |price: i32| price + price * rate / 100;
    rate = 20;
    println!("{} {}", with_tax(1000), rate); // 1100 20
}
