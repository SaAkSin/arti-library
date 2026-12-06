fn badge_line(prefix: &str, name: &str, ending: &str) -> String {
    format!("{}{}{}", prefix, name, ending)
}

fn main() {
    let prefix = String::from("책: ");
    let book = move |name: &str, ending: &str| badge_line(&prefix, name, ending);
    println!("{} {}", book("지도", "."), book("수첩", "!"));
}
