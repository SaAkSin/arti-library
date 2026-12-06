#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Shelf { type Item; }
fn ready(_: impl Shelf<Item: Copy>) {}
fn main() {}
