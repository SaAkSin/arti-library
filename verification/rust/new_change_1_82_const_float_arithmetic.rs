#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const fn portion(rate: f64) -> f64 { rate * 2.0 + 1.0 }
const SCORE: f64 = portion(5.0);
fn main() { println!("{}", SCORE); }
