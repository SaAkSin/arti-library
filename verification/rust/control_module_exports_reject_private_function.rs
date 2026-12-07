mod labels {
    fn raw_label() -> &'static str {
        "A-7"
    }
}

fn main() {
    println!("{}", labels::raw_label());
}
