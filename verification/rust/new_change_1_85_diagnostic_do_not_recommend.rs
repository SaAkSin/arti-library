#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[diagnostic::do_not_recommend]
impl<T: Copy> Select for T {}
trait Select {}
fn main() {}
