fn normalize_label(text: &str) -> String {
    text.trim().to_lowercase()
}

fn wrap_label(text: String) -> String {
    format!("[{}]", text)
}

fn main() {
    let make_label = |text: &str| wrap_label(normalize_label(text));
    println!("{} {}", make_label("  NAVY  "), make_label(" RUST "));
}
