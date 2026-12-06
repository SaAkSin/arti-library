#![allow(dead_code)]

use std::ops::Deref;
use std::pin::Pin;

struct ReadOnly<T>(T);
impl<T> Deref for ReadOnly<T> {
    type Target = T;

    fn deref(&self) -> &T { &self.0 }
}

struct Ledger;
impl Drop for Pin<ReadOnly<Ledger>> {
    fn drop(&mut self) {}
}

fn main() {}
