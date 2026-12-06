#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

enum NoError {}
fn ping() -> Result<(), NoError> { Ok(()) }
fn main() { ping(); }
