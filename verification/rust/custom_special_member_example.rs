use std::fmt;

struct ShelfTag(&'static str);

impl fmt::Display for ShelfTag {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(formatter, "[{}]", self.0)
    }
}

fn main() {
    let tag = ShelfTag("저온");
    println!("{}", tag);
}
