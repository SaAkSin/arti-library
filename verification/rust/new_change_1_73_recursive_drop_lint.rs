#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

struct Receipt;
impl Drop for Receipt {
    fn drop(&mut self) { let _ = Receipt; }
}
fn main() {
    if std::env::var_os("RUST_DEMONSTRATE_RECURSION").is_some() { let _item = Receipt; }
}
