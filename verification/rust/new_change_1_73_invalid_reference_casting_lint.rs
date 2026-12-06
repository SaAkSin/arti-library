#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() {}
fn reject(input: &u32) { let _ = unsafe { &mut *(input as *const u32 as *mut u32) }; }
