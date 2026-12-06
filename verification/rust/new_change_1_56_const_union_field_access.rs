#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

union Parcel { bytes: u16, signed: i16 }
const fn parcel() -> u16 { unsafe { Parcel { bytes: 12 }.bytes } }
const TOTAL: u16 = parcel();
fn main() { println!("{}", TOTAL); }
