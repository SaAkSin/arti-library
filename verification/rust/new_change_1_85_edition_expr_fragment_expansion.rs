#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! mode { ($candidate:expr) => { 3 }; (const $candidate:expr) => { 8 }; }
fn main() { println!("{}", mode!(const { 4 })); }
