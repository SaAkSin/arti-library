#![allow(dead_code, unused_variables, unused_imports)]

fn compare(first: fn(), second: fn()) -> bool { fixture_aux::same!(first, second) }
fn main() {}
