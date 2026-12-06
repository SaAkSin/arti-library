#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! size { () => { 6_u32 }; }
fn main() { size!{}.is_power_of_two(); }
