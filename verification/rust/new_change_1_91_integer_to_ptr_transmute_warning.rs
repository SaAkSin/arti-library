#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn address(bits: usize) -> *const u8 { unsafe { std::mem::transmute(bits) } }
fn main() {}
