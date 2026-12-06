use std::collections::HashSet;

fn main() {
    let mut codes = HashSet::new();
    println!("{} {} {}", codes.insert(7), codes.insert(7), codes.insert(8));
    println!("{} {} {}", codes.len(), codes.contains(&7), codes.contains(&9));
}
