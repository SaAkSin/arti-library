#![allow(dead_code)]

use fixture_aux::NeverTicket;
fn read(entry: NeverTicket) -> u32 { match entry {} }
fn main() {}
