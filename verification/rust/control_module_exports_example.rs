mod labels {
    fn raw_label() -> &'static str {
        "A-7"
    }

    pub fn label() -> String {
        format!("배송표 {}", raw_label())
    }
}

fn main() {
    println!("{}", labels::label());
}
