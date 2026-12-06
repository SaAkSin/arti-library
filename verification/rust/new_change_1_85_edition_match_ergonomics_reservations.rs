#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

fn main() { let [ref head] = &[4u32]; assert_eq!(*head, 4); }
