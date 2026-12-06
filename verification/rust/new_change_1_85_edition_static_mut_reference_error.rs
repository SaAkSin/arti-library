#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

static mut NEXT: u32 = 0;
fn status() { unsafe { let _next = &NEXT; } }
fn main() {}
