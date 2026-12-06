#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() {
    let complete @ (units, _) = (7, 9);
    println!("{} {}", complete.1, units);
}
