#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn size(value: u8) -> u8 { match value { 0..5 => 0, 6..=9 => 1, _ => 2 } }
fn main() {}
