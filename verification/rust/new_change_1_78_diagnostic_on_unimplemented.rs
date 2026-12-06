#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

#[diagnostic::on_unimplemented(message = "요금표 항목이 필요합니다")]
trait Ledger {}
fn account(_: impl Ledger) {}
fn main() { account(true); }
