#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! pending { ($body:block) => { async $body }; }
fn main() { let _ = pending!({ 4u8 }); }
