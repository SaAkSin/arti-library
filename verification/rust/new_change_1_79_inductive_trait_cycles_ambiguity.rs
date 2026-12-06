#![allow(dead_code, unused_variables, unused_imports)]

trait HasIndex {}
impl<T: HasIndex> HasIndex for Option<T> {}
fn main() {}
