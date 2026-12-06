#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! count { ($entry:pat) => { match 2 { $entry => 1, _ => 0 } }; }
fn main() { println!("{}", count!(1 | 2)); }
