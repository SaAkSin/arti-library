#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Scan { fn count<'l>(&'l self) -> impl Copy + use<Self>; }
fn main() {}
