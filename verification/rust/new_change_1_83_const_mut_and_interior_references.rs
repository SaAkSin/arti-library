#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const fn count() -> u32 { let mut total = 2; let slot = &mut total; *slot += 4; total }
const TOTAL: u32 = count();
fn main() { println!("{}", TOTAL); }
