fn main() {
    let normal = 4.0_f64;
    let invalid = f64::NAN;
    println!("{} {} {}", normal < 12.0, normal < invalid, normal >= invalid);
}
