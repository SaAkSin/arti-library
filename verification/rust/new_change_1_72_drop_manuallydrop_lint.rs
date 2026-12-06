#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() { drop(std::mem::ManuallyDrop::new(String::from("보관"))); }
