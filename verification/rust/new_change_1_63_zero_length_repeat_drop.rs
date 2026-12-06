#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Marker;
impl Drop for Marker { fn drop(&mut self) { println!("정리"); } }
fn main() { let _ = [Marker; 0]; println!("다음"); }
