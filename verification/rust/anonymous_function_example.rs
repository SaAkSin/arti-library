fn main() {
    let double = |x: i32| x * 2;
    let add = |a: i32, b: i32| -> i32 { a + b };
    println!("{}", add(double(4), 3)); // 11
}
