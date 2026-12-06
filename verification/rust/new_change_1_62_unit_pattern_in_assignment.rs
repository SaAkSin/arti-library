#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Empty;
fn main() { let mut pages = 0; (Empty, pages) = (Empty, 8); println!("{}", pages); }
