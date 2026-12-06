#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn draft<T: Default>() -> T { T::default() }
fn branch() { if true { return; } else { draft() }; }
fn main() {}
