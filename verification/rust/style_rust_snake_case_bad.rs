fn applyTwice(value: i32) -> i32 {
    let doubledValue = value * 2;
    doubledValue * 2
}

fn main() {
    println!("{}", applyTwice(1));
}
