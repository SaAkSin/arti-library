#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

mod local { pub struct Bin; }
mod remote { pub struct Bin; }
pub use local::*;
pub use remote::*;
fn main() {}
