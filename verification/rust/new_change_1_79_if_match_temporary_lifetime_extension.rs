#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() { let label = if true { &String::from("서고") } else { &String::from("창고") }; println!("{}", label); }
