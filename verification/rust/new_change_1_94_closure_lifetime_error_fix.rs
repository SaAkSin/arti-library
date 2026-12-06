fn use_it(f: impl Fn(&str) -> usize) -> usize { f("장부") }
fn main() { let _ = use_it(|entry| entry.len()); }
