#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const fn size<T: Copy>(_: &T) -> usize { 4 }
const HEIGHT: usize = size(&5u32);
fn main() { println!("{}", HEIGHT); }
