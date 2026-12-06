#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn rest() -> i32 { 2 }
const fn select() -> fn() -> i32 { rest }
const ROUTE: fn() -> i32 = select();
fn main() { println!("{}", ROUTE()); }
