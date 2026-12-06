#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! receive { (# $label:literal #) => {}; }
fn main() { receive!(#"서가"#); }
