#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

enum Never {}
fn badge() -> Result<u16, Never> { Ok(9) }
fn main() { badge(); }
