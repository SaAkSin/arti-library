#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const extern "system" fn records() -> i32 { 12 }
const COUNT: i32 = records();
fn main() { println!("{}", COUNT); }
