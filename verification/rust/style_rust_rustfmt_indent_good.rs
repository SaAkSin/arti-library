fn label(code: u16) -> &'static str {
    if code == 200 {
        "ok"
    } else {
        "other"
    }
}

fn main() {
    println!("{}", label(200));
}
