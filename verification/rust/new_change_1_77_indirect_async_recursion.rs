#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

async fn count(hops: u8) -> u8 { if hops == 0 { 0 } else { 1 + Box::pin(count(hops - 1)).await } }
fn main() {}
