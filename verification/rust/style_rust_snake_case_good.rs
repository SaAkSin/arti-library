fn apply_twice(value: i32) -> i32 {
    let doubled_value = value * 2;
    doubled_value * 2
}

fn main() {
    println!("{}", apply_twice(1));
}
