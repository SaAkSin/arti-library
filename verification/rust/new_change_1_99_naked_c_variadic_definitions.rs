#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[unsafe(naked)]
unsafe extern "C" fn record(_tag: u8, _rest: ...) { core::arch::naked_asm!("ret"); }
fn main() {}
