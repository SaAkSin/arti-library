fn main() {
    let summary = format!("속도 {:07.2} / 회차 {:04}", 7.5_f64, 9);
    println!("{}", summary);
    println!("{:07.2}", -7.5_f64);
}
