#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

enum Schedule { Morning { hour: u8 } }
use Schedule::Morning;
fn Morning() -> u8 { 8 }
fn main() { let _ = Morning(); }
