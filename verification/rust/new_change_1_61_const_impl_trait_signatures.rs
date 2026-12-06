#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const fn record(_: &impl Copy) -> impl Copy { 6_u8 }
const TAG: impl_dummy::Token = impl_dummy::Token;
mod impl_dummy { #[derive(Clone, Copy)] pub struct Token; }
fn main() { let _ = record(&TAG); }
