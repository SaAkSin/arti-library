#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Latch;
impl Latch { fn reading(&self) -> Option<u8> { None } }
impl Drop for Latch { fn drop(&mut self) { println!("닫음"); } }
fn main() {
    if let Some(value) = Latch.reading() {
        println!("{}", value);
    } else {
        println!("비어 있음");
    }
}
