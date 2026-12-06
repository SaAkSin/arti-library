#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! hold { ($candidate:expr) => { 7 }; }
fn main() { println!("{}", hold!(_)); }
