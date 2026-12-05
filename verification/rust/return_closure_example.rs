fn main() {
    fn multiplier(factor: i32) -> impl Fn(i32) -> i32 {
        move |x| x * factor
    }

    let triple = multiplier(3);
    println!("{}", triple(5)); // 15

    fn boxed(factor: i32) -> Box<dyn Fn(i32) -> i32> {
        Box::new(move |x| x * factor)
    }

    println!("{}", boxed(2)(5));
}
