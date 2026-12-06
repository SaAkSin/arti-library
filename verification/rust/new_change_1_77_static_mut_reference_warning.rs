#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

static mut TALLY: u8 = 0;
fn counter() { unsafe { let _view = &TALLY; } }
fn main() {}
