#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

trait Base {}
trait Extended: Base {}
fn select(item: &dyn Extended) -> &dyn Base { item }
fn main() {}
