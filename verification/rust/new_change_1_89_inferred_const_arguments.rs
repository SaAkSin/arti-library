#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn size<const N: usize>(list: [u32; N]) -> usize { N }
fn main() { println!("{}", size::<_>([3, 4])); }
