#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#![allow(unreachable_code)]
enum Never {}
fn stop() -> Never { loop {} }
fn trail() { let label: u8; stop(); let _sink = label; }
fn main() {}
