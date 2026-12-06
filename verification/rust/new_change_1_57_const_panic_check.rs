#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const fn hours(value: i32) -> i32 { if value < 0 { panic!("음수"); } value * 2 }
const COUNT: i32 = hours(3);
fn main() { println!("{}", COUNT); }
