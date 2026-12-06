#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Visit { fn turn(&self) where Self: Send; }
fn room(visitor: &(dyn Visit + Send)) { visitor.turn(); }
fn main() {}
