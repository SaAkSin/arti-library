#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn first(ptr: *const Vec<u8>) { unsafe { let _ = (*ptr)[0]; } }
fn main() {}
