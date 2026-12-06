#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! width { () => { 6_u8; }; }
fn answer() -> u8 { width!() }
fn main() {}
