mod labels {
    pub fn label() -> &'static str {
        "배송표"
    }

    pub fn batch() -> u32 {
        7
    }
}

use self::labels::label;

fn main() {
    println!("{} {}", label(), labels::batch());
}
