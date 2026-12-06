#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

union Parcel { count: u32 }
fn addr(item: &Parcel) -> *const u32 { &raw const item.count }
fn main() {}
