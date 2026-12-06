#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn adapt<'a: 'b, 'b>(view: std::cell::Cell<&'a mut u32>) -> std::cell::Cell<&'b mut dyn Send> { view }
fn main() {}
