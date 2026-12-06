#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#![allow(static_mut_refs)]
static mut PAGE: u8 = 7;
const SLOT: &mut u8 = unsafe { &mut PAGE };
fn main() {}
