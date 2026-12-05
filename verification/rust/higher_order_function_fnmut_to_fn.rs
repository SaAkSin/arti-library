fn main() {
    fn call_twice<F: Fn()>(f: F) {
        f();
        f();
    }

    let mut count = 0;
    call_twice(|| count += 1);
    println!("{}", count);
}
