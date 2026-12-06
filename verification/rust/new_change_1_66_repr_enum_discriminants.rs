#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[repr(u8)]
enum Mark { Open(u32) = 4, Closed = 12 }
fn main() { let _ = Mark::Open(8); }
