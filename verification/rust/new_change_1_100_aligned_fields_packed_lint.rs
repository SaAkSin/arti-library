#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#![allow(aligned_fields_in_packed)]
#[repr(align(16))]
struct Mark(u8);
#[repr(packed)]
struct Shelf(Mark);
fn main() {}
