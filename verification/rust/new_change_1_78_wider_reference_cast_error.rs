#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn cast() {
    let original = &mut 19_u16;
    let _converted = unsafe { &mut *(original as *mut u16 as *mut u64) };
}
fn main() {}
