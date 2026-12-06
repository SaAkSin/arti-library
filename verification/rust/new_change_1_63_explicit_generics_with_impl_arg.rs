#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn choose<T: From<u8>>(_: impl Copy) -> T { T::from(3) }
fn main() { let value = choose::<u32>(2); println!("{}", value); }
