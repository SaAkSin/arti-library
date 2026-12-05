fn main() {
    fn call_twice<F: FnOnce() -> String>(f: F) {
        f();
        f();
    }

    let name = String::from("flow");
    call_twice(move || name);
}
