#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct View<'a>(&'a u32);
fn open(value: &u32) -> View { View(value) }
fn main() {}
