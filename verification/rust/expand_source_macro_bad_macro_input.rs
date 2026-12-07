macro_rules! record_counts {
    ($($name:ident => $value:expr),+) => {
        $(const $name: u32 = $value;)+
    };
}

record_counts!(NORTH: 21);

fn main() {
    println!("{} {}", NORTH, SOUTH);
}
