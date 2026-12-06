#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const TOTAL: std::cell::Cell<u8> = std::cell::Cell::new(4);
fn main() { TOTAL.set(7); }
