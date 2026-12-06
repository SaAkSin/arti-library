#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Apply: Fn(u32) -> u32 {}
impl<T: Fn(u32) -> u32> Apply for T {}
fn ready(f: impl Apply) -> u32 { f(8) }
fn main() { println!("{}", ready(|row| row.wrapping_sub(2))); }
