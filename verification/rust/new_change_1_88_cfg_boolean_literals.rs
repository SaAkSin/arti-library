#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[cfg(true)]
fn marker() -> u8 { 6 }
#[cfg(false)]
fn marker() -> u8 { 2 }
fn main() { println!("{}", marker()); }
