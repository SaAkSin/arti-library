#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn first<'r#type>(value: &'r#type u8) -> &'r#type u8 { value }
fn main() { 'r#match: loop { break 'r#match; } }
