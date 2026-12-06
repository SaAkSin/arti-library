#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() { let wait = match 8u32 { ..=12 => "짧음", _ => "김" }; println!("{}", wait); }
