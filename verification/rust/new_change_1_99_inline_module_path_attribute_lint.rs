#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[path = "inventory.rs"]
mod inventory { pub const COUNT: u8 = 3; }
fn main() { let _ = inventory::COUNT; }
