#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[must_use]
trait Report {}
trait Inspect: Report {}
struct Entry;
impl Report for Entry {}
impl Inspect for Entry {}
fn open() -> impl Inspect { Entry }
fn main() { open(); }
