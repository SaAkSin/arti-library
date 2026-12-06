#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[unsafe(naked)]
pub unsafe extern "C" fn bridge() { core::arch::naked_asm!("ret"); }
fn main() {}
