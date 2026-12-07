mod labels {
    pub fn title() -> &'static str {
        "배송표"
    }
}

fn main() {
    println!("{}", labels::title());
}
