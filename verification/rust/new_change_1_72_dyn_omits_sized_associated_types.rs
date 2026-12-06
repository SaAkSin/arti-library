#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Marker { type Source where Self: Sized; fn code(&self) -> u32; }
fn show(_: &dyn Marker) {}
fn main() {}
