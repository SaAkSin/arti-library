fn main() {
    fn multiplier(factor: i32) -> impl Fn(i32) -> i32 {
        |x| x * factor
    }

    println!("{}", multiplier(3)(5));
}
