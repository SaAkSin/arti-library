fn main() {
    for value in [Some("8"), Some("x"), None] {
        match value {
            Some(t) if let Ok(n) = t.parse::<i32>() => println!("{}", n),
            _ => println!("no"),
        }
    }
}
