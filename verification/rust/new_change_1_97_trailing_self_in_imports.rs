#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

mod setup { pub const PORT: u8 = 8; }
use crate::setup::self as route;
fn main() { println!("{}", route::PORT); }
