#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[cfg(panic = "unwind")]
fn mode() -> u8 { 1 }
#[cfg(panic = "abort")]
fn mode() -> u8 { 0 }
fn main() { println!("{}", mode()); }
