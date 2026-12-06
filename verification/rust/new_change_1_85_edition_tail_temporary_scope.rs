#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn pages() -> usize { let list = std::cell::RefCell::new(vec![2u8]); list.borrow().len() }
fn main() { println!("{}", pages()); }
