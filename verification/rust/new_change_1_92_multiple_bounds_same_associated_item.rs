#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Store { type Item; }
fn save<T: Store<Item: Copy, Item: Send>>() {}
fn main() {}
