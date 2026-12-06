#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn load(hops: u8) -> impl Copy { if hops > 0 { load(hops - 1) } else { 3_u8 } }
fn main() { let _ = load(2); }
