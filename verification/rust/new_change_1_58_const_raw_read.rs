#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const VALUE: i32 = { let point = &17 as *const i32; unsafe { *point } };
fn main() { println!("{}", VALUE); }
