#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Visit { fn row(&self) -> impl Copy; }
struct Desk;
impl Visit for Desk { fn row(&self) -> impl Copy { 3u16 } }
fn main() {}
