#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

static NAMES: [u8; 2] = [7, 9];
const FIRST: &u8 = &NAMES[0];
fn main() { println!("{}", FIRST); }
