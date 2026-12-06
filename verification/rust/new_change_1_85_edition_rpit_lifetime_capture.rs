#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn checkout(_: &u32) -> impl Copy { 3u8 }
fn receipt() -> impl Copy { let slot = 9; checkout(&slot) }
fn main() {}
