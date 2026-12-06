#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Catalog { async fn open(&self) -> u8; }
struct Drawer;
impl Catalog for Drawer { async fn open(&self) -> u8 { 4 } }
fn main() {}
