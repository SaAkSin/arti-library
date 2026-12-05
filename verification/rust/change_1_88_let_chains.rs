fn main() {
    let config: Option<&str> = Some("8080");
    if let Some(text) = config && let Ok(port) = text.parse::<u16>() {
        println!("{}", port);
    }
}
