#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! present { () => { Some(4_u32) }; }
fn main() { let Some(row) = present!{} else { return; }; }
