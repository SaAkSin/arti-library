#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn inspect() { let _ = unsafe { std::slice::from_raw_parts(std::ptr::null::<u8>(), 0) }; }
fn main() {}
