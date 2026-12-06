#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Locate { type View<'a> where Self: 'a; }
struct Shelf(u32);
impl Locate for Shelf { type View<'a> = &'a u32; }
fn main() {}
