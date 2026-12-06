#![allow(dead_code, unused_variables, unused_imports)]

macro_rules! item { () => { struct Dock; }; }
#[doc(alias = "")]
item!();
fn main() {}
