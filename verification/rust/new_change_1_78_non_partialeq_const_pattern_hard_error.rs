#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Stamp;
const SEALED: Stamp = Stamp;
fn valid(value: Stamp) -> bool { match value { SEALED => true, _ => false } }
fn main() {}
