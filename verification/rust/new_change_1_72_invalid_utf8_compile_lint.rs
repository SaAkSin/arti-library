#![allow(dead_code, unused_variables, unused_imports)]

fn check() { let _ = unsafe { std::str::from_utf8_unchecked(&[0xAF]) }; }
fn main() {}
