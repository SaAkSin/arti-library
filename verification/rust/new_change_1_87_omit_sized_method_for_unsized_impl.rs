#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Scan { fn card() where Self: Sized; }
impl Scan for str {}
fn main() {}
