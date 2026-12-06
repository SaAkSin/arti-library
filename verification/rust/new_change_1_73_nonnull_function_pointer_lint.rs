#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn check(action: fn()) -> bool { (action as *const ()).is_null() }
fn main() {}
