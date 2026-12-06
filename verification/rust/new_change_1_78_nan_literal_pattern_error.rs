#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const EMPTY: f64 = f64::NAN;
fn status(measured: f64) -> bool { match measured { EMPTY => true, _ => false } }
fn main() {}
