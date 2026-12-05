use std::convert::Infallible;

fn always_ok() -> Result<u32, Infallible> {
    Ok(7)
}

fn main() {
    let value = match always_ok() {
        Ok(value) => value,
        Err(never) => match never {},
    };
    println!("{}", value);
}
