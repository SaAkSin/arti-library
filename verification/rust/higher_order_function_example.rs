fn main() {
    fn apply_twice<F: Fn(i32) -> i32>(f: F, x: i32) -> i32 {
        f(f(x))
    }

    println!("{}", apply_twice(|n| n + 3, 1)); // 7
}
