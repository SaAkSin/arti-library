#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#![allow(dependency_on_unit_never_type_fallback)]
fn output<P: Default>() -> P { P::default() }
fn status() { if true { return } else { output() }; }
fn main() {}
