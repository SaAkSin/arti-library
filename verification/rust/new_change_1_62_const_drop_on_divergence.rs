#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Marker;
impl Drop for Marker { fn drop(&mut self) { println!("완료"); } }
const M: Marker = Marker;
fn main() { let _ = (M, return); }
