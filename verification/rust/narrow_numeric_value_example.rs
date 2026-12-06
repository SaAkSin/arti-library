use std::convert::TryFrom;

fn main() {
    let reading = -12.75_f64;
    println!("{} {}", reading as i8, reading.round());
    println!("{} {}", 200.0_f64 as i8, f64::NAN as i8);
    println!("{}", 200_i16 as i8);
    println!("{} {}", i8::try_from(127_i16).is_ok(), i8::try_from(128_i16).is_ok());
}
