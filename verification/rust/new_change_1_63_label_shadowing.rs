#![allow(dead_code, unused_variables, unused_imports, unused_assignments, unused_mut)]

macro_rules! scope {
    ($item:expr) => {
        'section: loop { $item; break 'section; }
    };
}

fn main() {
    'section: loop { scope!(break 'section); }
}
