fn main() {
    let normal = 4.0_f64;
    let invalid = f64::NAN;
    println!("{:?}", normal.partial_cmp(&invalid));
}
