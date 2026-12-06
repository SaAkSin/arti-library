#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

const LOW: std::mem::ManuallyDrop<u8> = std::mem::ManuallyDrop::new(7);
fn same(value: std::mem::ManuallyDrop<u8>) -> bool { match value { LOW => true, _ => false } }
fn main() {}
