#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const extern "C" fn count() -> u16 { 8 }
const VALUE: u16 = count();
fn main() { println!("{}", VALUE); }
