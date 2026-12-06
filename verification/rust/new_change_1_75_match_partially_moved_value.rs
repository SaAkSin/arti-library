#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() {
    let item = (String::from("저장"), 8);
    drop(item.0);
    let result = match item { (_, count) => count };
    println!("{}", result);
}
