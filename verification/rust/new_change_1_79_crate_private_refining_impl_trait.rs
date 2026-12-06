#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

pub(crate) trait Count { fn read() -> impl Copy; }
struct Drawer;
impl Count for Drawer { fn read() -> u16 { 6 } }
fn main() {}
