#![allow(dead_code, unused_variables, unused_imports)]

trait RequiresCatalog {}
pub trait Entry {}
pub struct Record<T>(T);
impl<T> Entry for Record<T> where T: RequiresCatalog {}
fn main() {}
