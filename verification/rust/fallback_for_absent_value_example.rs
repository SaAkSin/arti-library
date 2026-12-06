fn reserve<T>(value: Option<T>, substitute: T) -> T {
    value.unwrap_or_else(|| {
        println!("대체");
        substitute
    })
}

fn main() {
    println!("{}", reserve(Some(0), 8));
    println!("{:?}", reserve(Some(""), "미정"));
    println!("{}", reserve(Some(false), true));
    println!("{:?}", reserve(None, "미정"));
}
