#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn number(measurement: Result<u8, !>) -> u8 { match measurement { Ok(value) => value } }
fn main() { println!("{}", number(Ok(8))); }
