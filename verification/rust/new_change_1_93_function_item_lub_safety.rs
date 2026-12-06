#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn hourly() -> u8 { 4 }
unsafe fn override_hours() -> u8 { 6 }
fn owner(active: bool) { let route = if active { hourly } else { override_hours }; let _: unsafe fn() -> u8 = route; }
fn main() {}
