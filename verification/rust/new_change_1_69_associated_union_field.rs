#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Stored { type Encoded; }
impl Stored for u16 { type Encoded = [u32; 2]; }
union Entry { stored: <u16 as Stored>::Encoded, empty: u8 }
fn main() {}
