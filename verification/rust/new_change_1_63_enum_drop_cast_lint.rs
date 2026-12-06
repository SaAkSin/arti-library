#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

enum Grade { Bronze, Silver }
impl Drop for Grade { fn drop(&mut self) {} }
fn main() { let _ = Grade::Silver as u8; }
