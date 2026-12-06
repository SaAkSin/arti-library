#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn bucket(input: usize) -> u8 { match input { 0..=3 => 0, 4.. => 1 } }
fn main() { println!("{}", bucket(6)); }
