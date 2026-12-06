#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn count(value: &mut u8) { *value += 1; }
const fn program() -> fn(&mut u8) { count }
const ROUTE: fn(&mut u8) = program();
fn main() { let mut n = 3; ROUTE(&mut n); println!("{}", n); }
