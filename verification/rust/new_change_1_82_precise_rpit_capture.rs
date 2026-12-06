#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn code<'first, 'later>(x: &'first u8, _: &'later u8) -> impl Copy + use<'first> { x }
fn main() {}
