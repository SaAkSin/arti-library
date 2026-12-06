#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

mod layout { use super as root; pub fn shelf() -> u8 { root::NUMBER } }
const NUMBER: u8 = 4;
fn main() { println!("{}", layout::shelf()); }
