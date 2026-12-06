#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Boxed<'a>(&'a String);
fn main() { let value = Boxed(&String::from("보관")); println!("{}", value.0); }
