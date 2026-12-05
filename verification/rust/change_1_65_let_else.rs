fn parse_port(text: &str) -> u16 {
    let Ok(port) = text.parse::<u16>() else {
        return 0;
    };
    port
}

fn main() {
    println!("{} {}", parse_port("8080"), parse_port("x"));
}
