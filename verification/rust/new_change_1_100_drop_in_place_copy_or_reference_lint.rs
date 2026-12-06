#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() {
    let amount = 7_u32;
    let mut borrowed = &amount;
    unsafe { std::ptr::drop_in_place(&raw mut borrowed); }
}
