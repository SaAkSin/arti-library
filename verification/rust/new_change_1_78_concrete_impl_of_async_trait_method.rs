#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Read { async fn answer() -> u32; }
struct Card;
impl Read for Card { fn answer() -> std::future::Ready<u32> { std::future::ready(4) } }
fn main() {}
