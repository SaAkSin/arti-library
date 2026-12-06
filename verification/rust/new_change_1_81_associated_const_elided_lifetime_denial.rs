#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Shelf<'a>(&'a str);
impl<'a> Shelf<'a> { const LABEL: &str = "서가"; }
fn main() {}
