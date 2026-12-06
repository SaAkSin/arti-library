#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[must_use]
async fn receipt() -> u32 { 7 }
async fn dispatch() { receipt().await; }
fn main() {}
