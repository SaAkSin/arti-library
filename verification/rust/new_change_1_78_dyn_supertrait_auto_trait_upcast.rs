#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Open: Send {}
fn change(leaf: &dyn Open) -> &(dyn Open + Send) { leaf }
fn main() {}
