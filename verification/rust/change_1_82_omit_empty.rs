use std::convert::Infallible;

fn always_ok() -> Result<u32, Infallible> {
    Ok(7)
}

fn main() {
    let Ok(value) = always_ok();
    println!("{}", value);
}
