#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Bin<const N: usize = 3, Item = u8>([Item; N]);
fn main() { let bin: Bin = Bin([2, 3, 4]); println!("{}", bin.0.len()); }
