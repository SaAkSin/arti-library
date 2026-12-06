#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[unsafe(naked)]
unsafe extern "custom" fn low_level_marker() { core::arch::naked_asm!("ret"); }
fn main() {}
