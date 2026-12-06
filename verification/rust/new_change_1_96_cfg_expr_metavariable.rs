#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! available {
    ($predicate:expr) => { #[cfg($predicate)] fn count() -> u8 { 6 } };
}
available!(all(true, panic = "unwind"));
fn main() { println!("{}", count()); }
