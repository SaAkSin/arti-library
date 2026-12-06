#![allow(dead_code, unused_variables, unused_imports)]

fn main() { let desk = std::sync::Mutex::new(8); let _ = desk.lock().unwrap(); }
