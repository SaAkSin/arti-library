#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Card {}
fn only_send(value: &(dyn Card + Send)) -> &dyn Send { value }
fn main() {}
